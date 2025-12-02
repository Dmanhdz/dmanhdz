"""
Script thay thế để tải dữ liệu từ Kaggle bằng cách sử dụng requests
Nếu không có Kaggle API, có thể thử cách này (nhưng thường cần đăng nhập)
"""

import requests
import os

def download_with_requests():
    """
    Thử tải trực tiếp từ URL (thường không hoạt động vì Kaggle yêu cầu đăng nhập)
    """
    # URL này có thể không hoạt động vì Kaggle yêu cầu authentication
    url = "https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset/download"
    
    print("Đang thử tải trực tiếp từ URL...")
    print("⚠️ Lưu ý: Phương pháp này thường không hoạt động vì Kaggle yêu cầu đăng nhập")
    
    try:
        response = requests.get(url, allow_redirects=True)
        if response.status_code == 200:
            with open('customer_shopping_behavior.csv', 'wb') as f:
                f.write(response.content)
            print("✅ Đã tải thành công!")
            return True
        else:
            print(f"❌ Không thể tải. Status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
        print("\n💡 Gợi ý: Sử dụng download_data.py với Kaggle API thay thế")
        return False

if __name__ == "__main__":
    download_with_requests()

