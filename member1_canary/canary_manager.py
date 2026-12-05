import os
def get_canary_files():
    folder = "decoy_environment"
    files = []
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        if os.path.isfile(path):
            files.append(path)
    return files
if __name__ == "__main__":
    canary_files = get_canary_files()
    print("Canary Files:")
    for file in canary_files:
        print(file)
def get_canary_folder():
    return "decoy_environment"