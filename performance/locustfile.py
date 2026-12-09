"""Prueba de carga simple sobre endpoints GET de JSONPlaceholder.

Ejecución headless (30 usuarios, 1 minuto):
    locust -f performance/locustfile.py --headless -u 30 -r 5 -t 1m \
        --host https://jsonplaceholder.typicode.com --html performance/report.html

Con interfaz web:
    locust -f performance/locustfile.py --host https://jsonplaceholder.typicode.com
"""
import random

from locust import HttpUser, between, task


class BlogReader(HttpUser):
    wait_time = between(1, 3)

    @task(5)
    def list_posts(self):
        with self.client.get("/posts", name="GET /posts", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"status {r.status_code}")
            elif len(r.json()) != 100:
                r.failure("cantidad inesperada de posts")

    @task(3)
    def get_single_post(self):
        post_id = random.randint(1, 100)
        with self.client.get(f"/posts/{post_id}", name="GET /posts/[id]", catch_response=True) as r:
            if r.status_code != 200:
                r.failure(f"status {r.status_code}")
            elif r.elapsed.total_seconds() > 1.5:
                r.failure("respuesta mayor a 1.5s")

    @task(1)
    def get_comments(self):
        post_id = random.randint(1, 100)
        self.client.get(f"/posts/{post_id}/comments", name="GET /posts/[id]/comments")
