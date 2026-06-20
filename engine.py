from datetime import datetime, timedelta

class AnalyticsEngine:
    """Processes inventory data to generate actionable financial and risk reports."""
    
    def __init__(self, inventory_list):
        self.inventory = inventory_list
        # InMemory storage for structured daily qualitative feedback
        self.daily_logs = {"pros": [], "cons": []}

    def get_expiry_risk_report(self, days_threshold=30):
        """Identifies products close to expiration to mitigate capital waste."""
        today = datetime.today().date()
        critical_window = today + timedelta(days=days_threshold)
        
        at_risk_stock = []
        for item in self.inventory:
            # Check if medicine expires within the upcoming critical window
            if today <= item.expiry_date <= critical_window:
                at_risk_stock.append({
                    "name": item.name,
                    "expiry": item.expiry_date,
                    "financial_exposure": item.buy_price * item.quantity # Cost price loss
                })
        return at_risk_stock

    def calculate_pnl_projections(self):
        """Calculates total potential revenue, total cost, and expected net profit."""
        total_cost = sum(item.buy_price * item.quantity for item in self.inventory)
        total_revenue = sum(item.sell_price * item.quantity for item in self.inventory)
        net_profit = total_revenue - total_cost
        
        return {
            "total_cost": total_cost,
            "total_revenue": total_revenue,
            "net_profit": net_profit
        }

    def log_daily_feedback(self, log_type, message):
        """Captures daily qualitative insights (Pros/Cons) for operational reviews."""
        if log_type in self.daily_logs:
            self.daily_logs[log_type].append(message)