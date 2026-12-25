import numpy as np
import pandas as pd
from sklearn.datasets import make_regression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA
from sklearn.metrics import mean_squared_error


np.random.seed(42)
queue_len = np.random.normal(50, 15, 50)
avg_wait = 2.0 * queue_len + np.random.normal(0, 5, 50)
abort_rate = 0.05 * queue_len + np.random.normal(0, 0.5, 50)
p99_wait = 3.5 * queue_len + np.random.normal(0, 8, 50)



columns=['queue_len', 'avg_wait', 'abort_rate', 'p99_wait']

df=pd.DataFrame(
    {
        'queue_len':queue_len,
        'avg_wait':avg_wait,
        'abort_rate':abort_rate,
        'p99_wait':p99_wait
    }
)

rng = np.random.default_rng(7)
m = 5

spike = pd.DataFrame({
    "queue_len":  rng.integers(20, 40, m),
    "avg_wait":   rng.uniform(15, 30, m).round(2),
    "abort_rate": np.clip(rng.normal(0.01, 0.003, m), 0, 1).round(4),
})
spike["p99_wait"] = (spike["avg_wait"] * rng.uniform(2.5, 4.0, m)).round(2)
spike = spike[columns]    # same column order as df


st=StandardScaler()
df_normalized=st.fit_transform(df)
spike_normalized=st.fit_transform(spike)

pca=PCA(n_components=2)
data=pca.fit(df_normalized)
msre_data=mean_squared_error(df_normalized,pca.inverse_transform(pca.transform(df_normalized)))


pca_spike=PCA(n_components=2)
spike_data=pca_spike.fit_transform(spike_normalized)
msre_spike=mean_squared_error(spike_normalized,pca.inverse_transform(pca.transform(spike_normalized)))


print(pca.explained_variance_ratio_)    # variance kept by each component
print(pd.DataFrame(pca.components_, columns=columns, index=["PC1", "PC2"]))
print(msre_data)
print(msre_spike)


#PART 2
import random

true_mean=[0.4,0.8]
estimates=[0.0,0.0]
counts=[0,0]
epsilon=0.1
random.seed(0)

for step in range(100):
    if(random.random()<epsilon):
        action=random.randrange(2)
    else:
        action=estimates.index(max(estimates))

    reward=random.gauss(true_mean[action],0.1)
    counts[action]+=1
    estimates[action]+=(reward-estimates[action])/counts[action]

print("counts: ",counts)
print("estimates: ",estimates)