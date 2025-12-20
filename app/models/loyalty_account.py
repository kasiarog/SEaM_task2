import math
from dotenv import load_dotenv
import os

load_dotenv()


class LoyaltyAccount:
    def __init__(
        self,
        points_balance=0,
        points_per_dollar=float(os.getenv("LOYALTY_PROGRAM_POINTS_PER_DOLLAR", "1")),
        dollars_per_point=float(os.getenv("LOYALTY_PROGRAM_DOLLARS_PER_POINT", "0.01")),
    ):
        self.points_balance = points_balance
        self.points_per_dollar = points_per_dollar
        self.dollars_per_point = dollars_per_point

    def add_points(self, points):
        self.points_balance += points

    def use_points(self, points):
        points_to_use = min(points, self.points_balance)
        self.points_balance -= points_to_use
        return points_to_use, points_to_use * self.dollars_per_point

    def calculate_points_earned(self, amount_spent):
        return math.floor(amount_spent * self.points_per_dollar)
