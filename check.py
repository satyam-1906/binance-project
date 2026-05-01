import logging
import os
from binance_common.configuration import ConfigurationRestAPI
from binance_common.constants import DERIVATIVES_TRADING_USDS_FUTURES_REST_API_PROD_URL
from binance_sdk_derivatives_trading_usds_futures.derivatives_trading_usds_futures import DerivativesTradingUsdsFutures
from binance_sdk_derivatives_trading_usds_futures.rest_api.models import ExchangeInformationResponse

logging.basicConfig(level=logging.INFO)
configuration = ConfigurationRestAPI(api_key=os.getenv("API_KEY"), api_secret=os.getenv("SECRET_KEY"), base_path=os.getenv("BASE_PATH"))

client = DerivativesTradingUsdsFutures(config_rest_api=configuration)

try:
    response = client.rest_api.open_interest(symbol="BTCUSDT")

    data: OpenInterestResponse = response.data()
    logging.info(f"exchange_information() response: {data}")
except Exception as e:
    logging.error(f"exchange_information() error: {e}")