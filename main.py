from dify_plugin import DifyPluginEnv, Plugin  # ty: ignore[import-not-found]

if __name__ == "__main__":
    Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=120)).run()
