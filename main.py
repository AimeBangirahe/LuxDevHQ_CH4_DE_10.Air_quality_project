from dags.data_fetcher import DataFetcher
from dags.db_processor import DBProcessor
import logging

from dags.towns_list import towns

logger = logging.getLogger(__name__)

if __name__ == "__main__":
	# Fetch Data
	data_fetcher = DataFetcher(towns=towns)
	data = data_fetcher.fetch_data()
	clean_data = data_fetcher.data_cleanup(data)
	aligned_data = data_fetcher.data_alignment(clean_data)
	
	# Loading Data
	data_loader = DBProcessor(aligned_data)
	data_loader.load_data()
	# mesurement_by_town = data_loader.get_measurements_by_town("nairobi", datetime(2025,10,13, 1),  datetime(2025,10,15, 23))
	data_loader.client.close()
