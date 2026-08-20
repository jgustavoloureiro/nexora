"""Interpretable churn model with temporal validation and calibration diagnostics."""
from __future__ import annotations
from dataclasses import dataclass
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, precision_recall_curve

@dataclass
class ChurnArtifacts:
    pipeline: Pipeline
    metrics: dict
    scored: pd.DataFrame


def build_pipeline(numeric, categorical):
    num=Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())])
    cat=Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('ohe',OneHotEncoder(handle_unknown='ignore'))])
    prep=ColumnTransformer([('num',num,numeric),('cat',cat,categorical)])
    return Pipeline([('prep',prep),('model',LogisticRegression(max_iter=1200,class_weight='balanced',C=.7))])


def temporal_train_test(df,date_col,cutoff):
    x=df.copy();x[date_col]=pd.to_datetime(x[date_col]);return x[x[date_col]<pd.Timestamp(cutoff)],x[x[date_col]>=pd.Timestamp(cutoff)]


def fit_churn(df,features,numeric,categorical,target='churn_d120',date_col='snapshot_month',cutoff='2026-04-01'):
    train,test=temporal_train_test(df,date_col,cutoff);pipe=build_pipeline(numeric,categorical);pipe.fit(train[features],train[target]);prob=pipe.predict_proba(test[features])[:,1]
    metrics={'roc_auc':roc_auc_score(test[target],prob),'pr_auc':average_precision_score(test[target],prob),'brier':brier_score_loss(test[target],prob),'n_train':len(train),'n_test':len(test)}
    scored=test[['account_id',target,date_col]].copy();scored['churn_probability']=prob;return ChurnArtifacts(pipe,metrics,scored)


def top_k_precision(y_true,prob,k=.10):
    n=max(1,int(len(prob)*k));idx=np.argsort(prob)[::-1][:n];return float(np.asarray(y_true)[idx].mean())
