## **Seasonal Lag Features**

For data with known seasonality, include lags at the seasonal period:

**Daily data with weekly pattern:**

- Lag-7: Same day last week

**Monthly data with yearly pattern:**

- Lag-12: Same month last year

**Hourly data with daily pattern:**

- Lag-24: Same hour yesterday
## **Choosing Number of Lags**

**Too few lags:**

- Miss important temporal patterns
- Model cannot capture longer-term dependencies

**Too many lags:**

- Curse of dimensionality
- Many lags may be uninformative
- Increased risk of overfitting

**Guidelines:**

1. Use autocorrelation function (ACF) to identify significant lags
2. Start with lags corresponding to known cycles (lag-7 for weekly patterns)
3. Use cross-validation to select optimal number