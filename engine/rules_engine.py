import yaml

class RulesConfig:
    def __init__(self, config):
        self.config = config

    @classmethod
    def load_from_file(cls, path):
        with open(path, 'r') as f:
            return cls(yaml.safe_load(f))

    def get(self, key, default=None):
        return self.config.get(key, default)
