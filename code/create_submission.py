import shutil
import os

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    code_dir = os.path.join(base_dir, "code")
    output_zip = os.path.join(base_dir, "code") # shutil.make_archive adds .zip

    print(f"Zipping {code_dir} to {output_zip}.zip ...")
    shutil.make_archive(output_zip, 'zip', code_dir)
    print("Done! You can upload code.zip to HackerRank.")

if __name__ == "__main__":
    main()
