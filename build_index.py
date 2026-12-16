"""Optional developer task. Requires scikit-learn. The deployed app only needs numpy."""
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from threadpoolctl import threadpool_limits
from catalog import docs
tf = TfidfVectorizer(stop_words='english', lowercase=True, token_pattern=r'[a-z]{3,}', sublinear_tf=True)
matrix=tf.fit_transform(docs)
svd=TruncatedSVD(n_components=128,n_iter=5,random_state=42)
with threadpool_limits(limits=2):
    vectors=svd.fit_transform(matrix)
vectors/=np.maximum(np.linalg.norm(vectors,axis=1,keepdims=True),1e-9)
np.savez_compressed(Path(__file__).with_name('search.npz'), terms=tf.get_feature_names_out().astype(str),
  idf=tf.idf_.astype('f'), projection=svd.components_.astype('f'), vectors=vectors.astype('f'))
