from fastapi import FastAPI, HTTPException, status
from typing import Dict, Any

app = FastAPI()

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

orders_dict: Dict[int, Dict[str, Any]] = {order["id"]: order for order in orders_list}


@app.get("/orders/{order_id}/payment")
def get_order_payment(order_id: int):
    try:
        if order_id == 0:
            raise ZeroDivisionError("Lỗi chia cho 0 giả định hệ thống bị sập")

        order = orders_dict.get(order_id)

        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Đơn hàng không tồn tại trên hệ thống!"
            )

        return {
            "statusCode": status.HTTP_200_OK,
            "message": "Tra cứu lịch sử thanh toán thành công",
            "data": {
                "order_id": order["id"],
                "code": order["code"],
                "payment_status": order["payment_status"],
                "method": order["method"]
            }
        }

    except HTTPException as http_exc:
        # Nếu là lỗi HTTPException do mình chủ động raise ở trên, cho phép đi tiếp
        raise http_exc

    except Exception as sys_exc:
        # Chặn Bẫy 2 (Crash Error - OWASP A05): Bọc toàn bộ unhandled exception lại
        # Tuyệt đối không để lộ Stack Trace ra response body
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Hệ thống đang gặp sự cố xử lý dữ liệu. Vui lòng liên hệ quản trị viên!"
        )