if __name__ == "__main__":
    from scripts.builder import build
    import os

    plugins = os.listdir("plugins")

    for plugin in plugins:
        if plugin.endswith(".py"):
            print(f"Building {plugin}...", flush=True)
            build(plugin[:-3])