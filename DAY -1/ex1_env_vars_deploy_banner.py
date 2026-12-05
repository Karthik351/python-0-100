import os

app = os.environ.get("APP_NAME", "auth-service")
env = os.environ.get("DEPLOY_ENV", "staging") 
build = os.environ.get("BUILD_NUMBER", "1")

build_number = int(build)
next_build = build_number + 1

print ("=== DEPLOYMENT SUMMARY ===")
print (f"App:        {app}")
print (f"Env:        {env}")
print (f"Build:      #{build_number}")
print (f"Next Build: #{next_build}")
if env.lower() == "production":
   print (f"WARNING: Production deployment in progress!")
     