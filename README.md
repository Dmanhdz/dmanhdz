# Phân tích và Trực quan hóa Hành vi Mua sắm của Khách hàng

## Mô tả dự án

Dự án này thực hiện phân tích và trực quan hóa dữ liệu về hành vi mua sắm của khách hàng, bao gồm:
1. Trực quan hóa dữ liệu ban đầu
2. Tiền xử lý dữ liệu (Data Cleaning, Integration, Transformation, Reduction)
3. Trực quan hóa dữ liệu sau khi làm sạch
4. So sánh dữ liệu trước và sau khi làm sạch
5. Áp dụng phương pháp học máy (K-Means Clustering)

## Dữ liệu

Dataset được sử dụng: [Customer Shopping Behavior Dataset](https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset)

## Cài đặt

### 1. Cài đặt Python

Đảm bảo bạn đã cài đặt Python 3.8 trở lên.

### 2. Cài đặt các thư viện cần thiết

```bash
pip install -r requirements.txt
```

### 3. Tải dữ liệu

**Cách 1: Tự động tải (Khuyến nghị)**

Chạy script Python để tự động tải dữ liệu:

```bash
python download_kaggle_data.py
```

Script sẽ tự động:
- Cài đặt thư viện cần thiết (kagglehub)
- Tải dataset từ Kaggle
- Lưu file `customer_shopping_behavior.csv` vào thư mục hiện tại

**Cách 2: Tải thủ công**

1. Truy cập link Kaggle: https://www.kaggle.com/datasets/ayeshasiddiqa123/customer-shopping-behavior-dataset
2. Tải file CSV về máy
3. Đặt tên file là `customer_shopping_behavior.csv`
4. Đặt file trong cùng thư mục với notebook `customer_shopping_analysis.ipynb`

### 4. Chạy notebook

```bash
jupyter notebook customer_shopping_analysis.ipynb
```

Hoặc sử dụng JupyterLab:

```bash
jupyter lab customer_shopping_analysis.ipynb
```

## Cấu trúc dự án

```
.
├── customer_shopping_analysis.ipynb  # Notebook chính chứa toàn bộ phân tích
├── customer_shopping_behavior.csv    # File dữ liệu (cần tải từ Kaggle)
├── requirements.txt                  # Danh sách các thư viện cần thiết
└── README.md                         # File hướng dẫn này
```

## Nội dung phân tích

### 1. Trực quan hóa dữ liệu ban đầu
- Thống kê mô tả
- Kiểm tra giá trị thiếu
- Phân phối các biến phân loại
- Phân phối các biến số
- Boxplot để phát hiện outliers
- Ma trận tương quan

### 2. Tiền xử lý dữ liệu

#### 2.1. Làm sạch dữ liệu (Data Cleaning)
- Loại bỏ dòng trùng lặp
- Xử lý giá trị thiếu (điền bằng median cho biến số, mode cho biến phân loại)
- Xử lý outliers bằng phương pháp IQR

#### 2.2. Tích hợp dữ liệu (Data Integration)
- Chuẩn hóa định dạng ngày tháng
- Tạo các biến mới từ dữ liệu hiện có

#### 2.3. Biến đổi dữ liệu (Data Transformation)
- Mã hóa các biến phân loại bằng LabelEncoder
- Chuẩn hóa các biến số bằng StandardScaler

#### 2.4. Thu giảm dữ liệu (Data Reduction)
- Loại bỏ các cột không cần thiết
- Lấy mẫu dữ liệu nếu quá lớn

### 3. Trực quan hóa dữ liệu sau khi làm sạch
- Thống kê mô tả sau khi làm sạch
- Kiểm tra giá trị thiếu
- Phân phối các biến số sau khi làm sạch

### 4. So sánh dữ liệu trước và sau khi làm sạch
- Bảng so sánh tổng quan
- Biểu đồ so sánh số dòng, số cột, giá trị thiếu, dòng trùng lặp
- So sánh phân phối các biến số

### 5. Học máy: Phân cụm K-Means
- Xác định số cụm tối ưu bằng Elbow method và Silhouette score
- Thực hiện phân cụm với số cụm tối ưu
- Phân tích đặc điểm của từng cụm
- Trực quan hóa phân cụm bằng PCA (2D)

## Kết quả

Notebook sẽ tạo ra các biểu đồ và bảng thống kê để:
- Hiểu rõ cấu trúc và đặc điểm của dữ liệu
- So sánh hiệu quả của quá trình tiền xử lý
- Phân cụm khách hàng dựa trên hành vi mua sắm
- Đưa ra các insights về các nhóm khách hàng khác nhau

## Lưu ý

- Đảm bảo file dữ liệu được đặt đúng tên và vị trí
- Một số biểu đồ có thể cần điều chỉnh tùy theo cấu trúc dữ liệu thực tế
- Thời gian chạy có thể lâu nếu dữ liệu lớn

## Tác giả

Dự án được thực hiện cho môn Phân tích và Trực quan hóa Dữ liệu

## License

Dự án này chỉ phục vụ mục đích học tập và nghiên cứu.

