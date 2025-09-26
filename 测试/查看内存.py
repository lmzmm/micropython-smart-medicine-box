import gc
print("free:", gc.mem_free())
print("used:", gc.mem_alloc())
gc.collect()
