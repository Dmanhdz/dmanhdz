"""
Script để tải dữ liệu từ Kaggle
Sử dụng opendatasets - cách đơn giản hơn
"""

import os
import subprocess
import sys

# Fix encoding cho Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def install_opendatasets():
    """Cài đặt thư viện opendatasets nếu chưa có"""
    try:
        import opendatasets as od
        print("✅ opendatasets đã được cài đặt")
        return True
    except ImportError:
        print("Đang cài đặt opendatasets...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "opendatasets", "-q"])
            print("✅ Đã cài đặt opendatasets thành công!")
            return True
        except Exception as e:
            print(f"❌ Lỗi khi cài đặt: {str(e)}")
            return False

def download_dataset():
    """Tải dataset từ Kaggle sử dụng opendatasets"""
    try:
        import opendatasets as od
        
        dataset_url = "https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset"
        output_file = "customer_shopping_behavior.csv"
        
        print(f"\n{'='*60}")
        print("ĐANG TẢI DỮ LIỆU TỪ KAGGLE")
        print(f"{'='*60}")
        print(f"Dataset: {dataset_url}")
        print("\n⚠️ LƯU Ý: Bạn sẽ cần nhập Kaggle username và API key")
        print("Để lấy API key:")
        print("1. Truy cập: https://www.kaggle.com/settings")
        print("2. Scroll xuống phần 'API' và click 'Create New Token'")
        print("3. File kaggle.json sẽ được tải về")
        print("4. Mở file và copy 'username' và 'key'")
        print(f"{'='*60}\n")
        
        # Tải dataset
        print("Đang tải... (có thể mất vài phút)")
        od.download(dataset_url)
        
        # Tìm file CSV đã tải
        dataset_folder = "customer-shopping-behavior-dataset"
        if os.path.exists(dataset_folder):
            files = os.listdir(dataset_folder)
            csv_files = [f for f in files if f.endswith('.csv')]
            
            if csv_files:
                # Copy file CSV ra thư mục gốc
                import shutil
                source_file = os.path.join(dataset_folder, csv_files[0])
                shutil.copy(source_file, output_file)
                print(f"\n✅ Đã tải thành công! File: {output_file}")
                
                # Xóa thư mục tạm (tùy chọn)
                try:
                    shutil.rmtree(dataset_folder)
                    print("✅ Đã dọn dẹp thư mục tạm")
                except:
                    pass
                
                return True
            else:
                print(f"\n❌ Không tìm thấy file CSV trong {dataset_folder}")
                return False
        else:
            print(f"\n❌ Không tìm thấy thư mục {dataset_folder}")
            return False
            
    except Exception as e:
        print(f"\n❌ Lỗi khi tải dữ liệu: {str(e)}")
        print("\n💡 Gợi ý:")
        print("   - Đảm bảo bạn đã nhập đúng username và API key")
        print("   - Kiểm tra kết nối internet")
        return False

def main():
    print("=" * 60)
    print("SCRIPT TẢI DỮ LIỆU TỪ KAGGLE")
    print("=" * 60)
    
    # Kiểm tra và cài đặt opendatasets
    if not install_opendatasets():
        print("\n❌ Không thể cài đặt opendatasets. Vui lòng cài thủ công:")
        print("   pip install opendatasets")
        return
    
    # Tải dữ liệu
    if download_dataset():
        print("\n" + "="*60)
        print("✅ HOÀN THÀNH! Bạn có thể chạy notebook bây giờ.")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("❌ Không thể tải dữ liệu. Vui lòng thử lại hoặc tải thủ công.")
        print("="*60)

if __name__ == "__main__":
    main()

