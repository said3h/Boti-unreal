import unreal

def log(msg):
    unreal.log(f"[ScrapMetal] {msg}")

log("Python interpreter is working inside Unreal Editor")
log(f"Unreal engine version: {unreal.get_engine_version()}")
log("Script execution test PASSED")