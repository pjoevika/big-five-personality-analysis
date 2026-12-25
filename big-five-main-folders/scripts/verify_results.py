"""Independent numerical audit of aggregate results; never exports respondent records."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]

def r_sample(n, size, seed=437):
    # Match R's Mersenne-Twister initialization and rejection sampling (R >= 3.6).
    for _ in range(50):
        seed = (69069 * seed + 1) & 0xffffffff
    state = []
    for _ in range(625):
        seed = (69069 * seed + 1) & 0xffffffff
        state.append(seed)
    rng = np.random.RandomState()
    rng.set_state(('MT19937', np.array(state[1:], dtype=np.uint32), 624, 0, 0.))
    def words():
        while True:
            yield from rng.randint(0, 2**32, size=65536, dtype=np.uint32)
    stream = words()
    pool = np.arange(n)
    result = np.empty(size, dtype=np.int64)
    for j in range(size):
        k = n - j
        bits = (k - 1).bit_length()
        while True:
            v = 0
            for _ in range(0, bits + 1, 16):
                v = (v << 16) + (int(next(stream)) >> 16)
            v &= (1 << bits) - 1
            if v < k:
                break
        result[j] = pool[v]
        pool[v] = pool[k - 1]
    return result

def metrics(R, L, psi):
    return (np.sum(L**2) / len(R),
            np.linalg.norm(R - (L @ L.T + np.diag(psi))) / np.linalg.norm(R),
            np.min(psi))

def extraction(R, rank):
    w, V = np.linalg.eigh(R)
    return V[:, -rank:] * np.sqrt(np.maximum(w[-rank:], 0))

def factor_ml(R, rank):
    p = len(R)
    def objective(psi):
        s = np.sqrt(psi)
        w, V = np.linalg.eigh(R / np.outer(s, s))
        L = (s[:, None] * V[:, -rank:]) * np.sqrt(np.maximum(w[-rank:] - 1, 0))
        f = np.sum(w[:-rank] - np.log(w[:-rank]) - 1)
        g = (np.sum(L**2, axis=1) + psi - np.diag(R)) / psi**2
        return f, g, L
    start = (1 - .5 * rank / p) / np.diag(np.linalg.inv(R))
    fit = minimize(lambda x: objective(x)[:2], start, jac=True,
                   method='L-BFGS-B', bounds=[(.005, 1)] * p,
                   options={'ftol': 1e-13, 'gtol': 1e-8, 'maxiter': 1000})
    if not fit.success:
        raise RuntimeError(fit.message)
    return metrics(R, objective(fit.x)[2], fit.x)

XCOL = [*range(6, 12), *range(18, 24)]
YCOL = [*range(0, 6), *range(24, 30)]

def whiten(C):
    d, V = np.linalg.eigh(C)
    return (V * (1 / np.sqrt(d))) @ V.T

def cca(Z):
    X, Y = Z[:, XCOL], Z[:, YCOL]
    cov = np.cov(X, Y, rowvar=False)
    W, Q = whiten(cov[:12, :12]), whiten(cov[12:, 12:])
    U, r, Vt = np.linalg.svd(W @ cov[:12, 12:] @ Q)
    return W @ U, Q @ Vt.T, r

def loadings(Z, U, V):
    X, Y = Z[:, XCOL], Z[:, YCOL]
    a = np.corrcoef(X, X @ U, rowvar=False)[:12, 12:]
    b = np.corrcoef(Y, Y @ V, rowvar=False)[:12, 12:]
    return np.vstack((a, b))

def audit(path):
    df = pd.read_csv(path)
    cols = [next(c for c in df if c.startswith(f'{d}{j}_')) for d in 'NEOAC' for j in range(1, 7)]
    X = df[cols].to_numpy(float)
    assert np.isfinite(X).all() and (X >= 10).all() and (X <= 50).all()
    assert np.equal(X, np.floor(X)).all()
    assert df['Respondent_ID'].notna().all() and not df['Respondent_ID'].duplicated().any()
    n = len(X)
    ix = r_sample(n, int(.7 * n))
    keep = np.ones(n, dtype=bool)
    keep[ix] = False
    A, B = X[ix], X[keep]
    mu, sd = A.mean(axis=0), A.std(axis=0, ddof=1)
    Z, Zv = (A - mu) / sd, (B - mu) / sd
    R = np.corrcoef(Z, rowvar=False)
    w = np.linalg.eigvalsh(R)[::-1]
    pve = w / w.sum()
    pca = pd.DataFrame({'component': np.arange(1,31), 'eigenvalue': w,
                        'variance_explained': pve, 'cumulative_variance': pve.cumsum()})
    L = extraction(R, 5)
    pca_fa = metrics(R, L, 1 - np.sum(L**2, axis=1))
    # Match the R iterated principal-axis initialization and convergence rule.
    h = np.ones(len(R))
    for it in range(1, 10001):
        reduced = R.copy()
        np.fill_diagonal(reduced, h)
        L = extraction(reduced, 5)
        new = np.sum(L**2, axis=1)
        change = np.max(np.abs(new - h))
        h = new
        if change < 1e-7:
            break
    else:
        raise RuntimeError('Iterated extraction failed to converge')
    iter_fa = metrics(R, L, 1 - h)
    dim = {r: factor_ml(R, r) for r in (4, 5, 6)}
    fields = ['common_variance_share','relative_frobenius_error','min_uniqueness']
    efa = pd.DataFrame([pca_fa, iter_fa, dim[5]], columns=fields)
    efa.insert(0, 'method', ['PCA-based','Iterated PCA','Gaussian ML'])
    dims = pd.DataFrame(list(dim.values()), columns=fields)
    dims.insert(0,'factors',list(dim))
    U,V,r = cca(Z)
    Ur,Vr,rr = cca(Zv)
    fixed = np.diag(np.corrcoef(Zv[:,XCOL] @ U, Zv[:,YCOL] @ V, rowvar=False)[:12,12:])
    load, loadr = loadings(Z,U,V), loadings(Zv,Ur,Vr)
    agree = np.array([abs(np.corrcoef(load[:,j],loadr[:,j])[0,1]) for j in range(12)])
    ccatab = pd.DataFrame({'pair': np.arange(1,13), 'discovery_correlation': r,
                           'fixed_validation_correlation': fixed,
                           'refit_validation_correlation': rr,
                           'structure_loading_agreement': agree,
                           'discovery_squared_correlation': r**2})
    stats = {'respondents':n,'raw_fields':df.shape[1],'facet_scores':X.shape[1],
             'discovery_n':len(A),'validation_n':len(B),'missing_facet_scores':np.isnan(X).sum(),
             'duplicate_identifiers':df['Respondent_ID'].duplicated().sum(),
             'duplicate_full_records':df.duplicated().sum(),
             'duplicate_facet_profiles':df[cols].duplicated().sum(),
             'missing_country':df.Country.isna().sum(),'minimum_facet_score':X.min(),
             'maximum_facet_score':X.max()}
    assert list(stats.values()) == [145388,40,30,101771,43617,0,0,0,1,140,10,50]
    assert it == 22
    np.testing.assert_allclose(w[4:6],[2.1704,1.0207],atol=5e-5,rtol=0)
    np.testing.assert_allclose(pve.cumsum()[[0,2,4,5,10,17]],[.2469,.5127,.6663,.7003,.8129,.9108],atol=5e-5,rtol=0)
    np.testing.assert_allclose(efa[fields],[[.6663,.1254,.1716],[.6029,.0917,.1730],[.6018,.0939,.1564]],atol=5e-5,rtol=0)
    np.testing.assert_allclose(dims.relative_frobenius_error,[.1938,.0939,.0734],atol=5e-5,rtol=0)
    np.testing.assert_allclose(ccatab.iloc[:3,1:5],[[.8410,.8416,.8419,.9996],[.7917,.7930,.7933,.9992],[.6545,.6552,.6554,.9994]],atol=5e-5,rtol=0)
    return {'dataset_summary':pd.DataFrame(stats.items(),columns=['metric','value']),
            'pca_variance':pca,'efa_estimation':efa,'efa_dimension_fit':dims,'cca_validation':ccatab}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=ROOT/'private-data/johnson2014_ipip300_facets.csv')
    parser.add_argument('--write-tables', action='store_true', help='Regenerate aggregate tables only')
    args = parser.parse_args()
    tables = audit(args.data)
    for name, table in tables.items():
        dest = ROOT/'results'/f'{name}.csv'
        if args.write_tables:
            table.to_csv(dest, index=False, float_format='%.9f')
        else:
            saved = pd.read_csv(dest)
            pd.testing.assert_frame_equal(table, saved, check_dtype=False, atol=1e-8, rtol=1e-8)
        print(f'PASS: {name}')
    print('Verified discovery split, PCA, EFA extraction/ML and CCA; no respondent-level exports.')

if __name__ == '__main__':
    main()
