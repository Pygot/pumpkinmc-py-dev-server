CONFIG_FILE = ".config"



class Config:
    def __init__(self):
        self.config = {}

    def load_config(self):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                key, value = line.split("=", 1)
                if value: self.config[key] = value  # key created only if value
        return self.config

    def get(self, key):
        if key in self.config:
            return self.config[key]
        else:
            raise KeyError(key)



if __name__ != "__main__":
    config = Config()
    config.load_config()