import requests


class APIError(Exception):
    pass


class APIClient:

    def __init__(self):
        self.base_url = "http://127.0.0.1:8000"
        self.session = requests.Session()

    def request(self, method, endpoint, **kwargs):

        try:
            response = self.session.request(
                method,
                self.base_url + endpoint,
                timeout=10,
                **kwargs
            )

            response.raise_for_status()

            if not response.content:
                return None

            return response.json()

        except requests.RequestException as error:

            if error.response is not None:
                try:
                    detail = error.response.json().get(
                        "detail", error.response.text
                    )
                except ValueError:
                    detail = error.response.text

                raise APIError(
                    f"خطای سرور: {detail}"
                ) from error

            raise APIError(
                "ارتباط با سرور برقرار نشد."
            ) from error

    def get_products(self):
        return self.request("GET", "/products/")

    def create_product(self, name, image, price, stock):
        return self.request(
            "POST",
            "/products/",
            json={
                "name": name,
                "image": image,
                "price": str(price),
                "stock": stock
            }
        )

    def update_product(self, product_id, data):
        return self.request(
            "PUT",
            f"/products/{product_id}",
            json=data
        )

    def delete_product(self, product_id):
        return self.request(
            "DELETE",
            f"/products/{product_id}"
        )
