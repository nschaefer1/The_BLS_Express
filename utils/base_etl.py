
class BaseETL:

    def run_etl(self):
        raise NotImplementedError("Subclasses must implement run_etl")