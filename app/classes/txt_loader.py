class TxtLoader:

    @staticmethod
    def read(path) -> list:
        with open(path , 'r') as f:
            result = f.readlines()
        return result 