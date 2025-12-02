"""
Script đơn giản để tải dữ liệu từ Kaggle
Sử dụng kagglehub - cách mới nhất và đơn giản nhất
"""

import os
import subprocess
import sys

# Fix encoding cho Windows
if sys.platform == 'win32':
    try:
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    except:
        pass

def install_kagglehub():
    """Cài đặt thư viện kagglehub"""
    try:
        import kagglehub
        print("Kagglehub da duoc cai dat")
        return True
    except ImportError:
        print("Dang cai dat kagglehub...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "kagglehub", "-q"])
            print("Da cai dat kagglehub thanh cong!")
            return True
        except Exception as e:
            print(f"Loi khi cai dat: {str(e)}")
            return False

def download_dataset():
    """Tải dataset từ Kaggle sử dụng kagglehub"""
    try:
        import kagglehub
        
        dataset_path = "ayeshasiddiqa123/customer-shopping-behavior-dataset"
        output_file = "customer_shopping_behavior.csv"
        
        print("\n" + "="*60)
        print("DANG TAI DU LIEU TU KAGGLE")
        print("="*60)
        print(f"Dataset: {dataset_path}")
        print("Dang tai... (co the mat vai phut)")
        
        # Tải dataset
        path = kagglehub.dataset_download(dataset_path)
        print(f"Da tai ve thu muc: {path}")
        
        # Tìm file CSV
        if os.path.exists(path):
            # Tìm tất cả file CSV
            csv_files = []
            for root, dirs, files in os.walk(path):
                for file in files:
                    if file.endswith('.csv'):
                        csv_files.append(os.path.join(root, file))
            
            if csv_files:
                # Copy file CSV đầu tiên
                import shutil
                source_file = csv_files[0]
                shutil.copy(source_file, output_file)
                print(f"\nDa tai thanh cong! File: {output_file}")
                print(f"Kich thuoc: {os.path.getsize(output_file) / 1024:.2f} KB")
                return True
            else:
                print(f"\nKhong tim thay file CSV trong {path}")
                return False
        else:
            print(f"\nKhong tim thay thu muc {path}")
            return False
            
    except Exception as e:
        print(f"\nLoi khi tai du lieu: {str(e)}")
        print("\nGoi y:")
        print("   - Kiem tra ket noi internet")
        print("   - Dataset co the can dang nhap Kaggle")
        return False

def main():
    print("=" * 60)
    print("SCRIPT TAI DU LIEU TU KAGGLE")
    print("=" * 60)
    
    if not install_kagglehub():
        print("\nKhong the cai dat kagglehub. Vui long cai thu cong:")
        print("   pip install kagglehub")
        return
    
    if download_dataset():
        print("\n" + "="*60)
        print("HOAN THANH! Ban co the chay notebook bay gio.")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("Khong the tai du lieu tu dong.")
        print("Vui long tai thu cong tu:")
        print("https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset")
        print("="*60)

if __name__ == "__main__":
    main()

