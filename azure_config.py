from azureml.core import Workspace

# connect ke Azure (dummy config)
ws = Workspace.from_config()
print(ws.name, ws.location)
