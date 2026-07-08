from configparser import ConfigParser

config = ConfigParser()
config.read("config.ini")

print("Host:", config["database"]["host"])
print("User:", config["database"]["user"])
print("Database:", config["database"]["database"])