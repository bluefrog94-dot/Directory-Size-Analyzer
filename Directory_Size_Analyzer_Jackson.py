import os


class DirectoryAnalyzer:
    def __init__(self, folder):
        self.folder = folder

    def get_folder_size(self, folder):
        total = 0
        for dirpath, dirnames, filenames in os.walk(folder):
            for filename in filenames:
                file_path = os.path.join(dirpath, filename)
                try:
                    total += os.path.getsize(file_path)
                #inacessible:
                except OSError:
                    pass
        return total

    def list_contents(self):
        total = 0
        try:
            #look at contents of dir
            entries = list(os.scandir(self.folder))
        #inacessible
        except OSError:
            print("  (cannot access this directory)")
            return 0
        for entry in entries:
            try:
                if entry.is_dir():
                    size = self.get_folder_size(entry.path)
                    print(f"  [Directory]  {entry.name}: {self.human_readable(size)}")
                else:
                    size = os.path.getsize(entry.path)
                    print(f"  [File] {entry.name}: {self.human_readable(size)}")
                total += size
            #inacessible    
            except OSError:
                print(f"  [SKIP] {entry.name}: (access denied)")
        return total

    @staticmethod
    def human_readable(size):
        for unit in ['bytes', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024:
                return f"{size:.2f} {unit}"
            size = size / 1024
        return f"{size:.2f} PB"

    def analyze(self):
        print(f"Analyzing directory: {os.path.abspath(self.folder)}")
        print("Contents:")
        total = self.list_contents()
        print(f"Total size: {self.human_readable(total)}")


folder = input("Enter a directory path (press Enter for current folder): ").strip()

#check if folder exists
while folder != "" and not os.path.isdir(folder):
    print(f"Error: '{folder}' is not a valid directory.")
    folder = input("Enter a directory path (press Enter for current folder): ").strip()

if folder == "":
    folder = "."

analyzer = DirectoryAnalyzer(folder)
analyzer.analyze()


