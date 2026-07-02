# **Test case 1**

# * **Dữ liệu gửi lên:** `order_id = 999`
# * **Kết quả hiện tại:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "message": "Order not found"
#     }
#     ```
# * **Kết quả đúng mong muốn:**

#   * HTTP Status: **404 Not Found**
#   * Body:

#     ```json
#     {
#       "detail": "Order not found"
#     }
#     ```
# * **Lỗi phát hiện:** API trả về mã trạng thái **200 OK** mặc dù đơn hàng không tồn tại. Điều này vi phạm chuẩn RESTful, vì khi không tìm thấy tài nguyên phải trả về **404 Not Found**.

# ---

# **Test case 2**

# * **Dữ liệu gửi lên:** `order_id = 1`
# * **Kết quả hiện tại:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "id": 1,
#       "customer_name": "Nguyen Van A",
#       "total_amount": 1500000.0,
#       "profit_margin": 0.25,
#       "supplier_id": "SUP_DELL_01"
#     }
#     ```
# * **Kết quả đúng mong muốn:**

#   * HTTP Status: **200 OK**
#   * Body:

#     ```json
#     {
#       "id": 1,
#       "customer_name": "Nguyen Van A",
#       "total_amount": 1500000.0
#     }
#     ```
# * **Lỗi phát hiện:** API trả về cả hai trường nhạy cảm **profit_margin** và **supplier_id**, gây rò rỉ dữ liệu nội bộ. Cần sử dụng **Response Model (DTO)** để chỉ trả về các trường được phép công khai.

