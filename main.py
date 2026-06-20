from datetime import datetime
# Importing our core objects
from app import Medicine 
from engine import AnalyticsEngine

def run_pharmacy_system():
    print("=== PHARMACY MANAGEMENT & ANALYTICS SYSTEM ===\n")
    
    # 1. Generating Mock Inventory Data for evaluation
    inventory = [
        Medicine("Panadol", buy_price=10.0, sell_price=15.0, quantity=100),
        Medicine("Augmentin", buy_price=80.0, sell_price=110.0, quantity=4) # Stock Deficit
    ]
    
    # Manually injecting expiry dates for testing the engine
    inventory[0].expiry_date = datetime.strptime("2027-12-30", "%Y-%m-%d").date()
    # Medicine expiring very soon to test risk mitigation
    inventory[1].expiry_date = datetime.strptime("2026-07-05", "%Y-%m-%d").date() 
    
    # 2. Initialize the Analytical Engine
    engine = AnalyticsEngine(inventory)
    
    # 3. Log daily operational feedback (Pros & Cons)
    engine.log_daily_feedback("pros", "High volume sales recorded for Panadol today.")
    engine.log_daily_feedback("cons", "Customers complained about Augmentin shortage.")
    
    # 4. Generate and display financial KPI report
    financials = engine.calculate_pnl_projections()
    print("--- FINANCIAL PERFORMANCE REPORT ---")
    print(f"Total Invested Capital (Cost): {financials['total_cost']} EGP")
    print(f"Projected Revenue: {financials['total_revenue']} EGP")
    print(f"Expected Net Profit: {financials['net_profit']} EGP\n")
    
    # 5. Generate and display expiration risk report
    print("--- RISK & LOSS MITIGATION REPORT ---")
    risk_report = engine.get_expiry_risk_report(days_threshold=30)
    for report in risk_report:
        print(f"⚠️ RISK: {report['name']} expires on {report['expiry']}.")
        print(f"   Financial Exposure (Potential Loss): {report['financial_exposure']} EGP")
        print("   Action Required: Apply discounts or return to supplier immediately.\n")

    # 6. Smart Business Recommendations
    print("--- SMART BUSINESS RECOMMENDATIONS ---")
    for item in inventory:
        if item.quantity <= 5:
            print(f"💡 DEFICIT ALERT: Stock level for {item.name} is low ({item.quantity} units left).")
            print("   Action Required: Reorder to capture lost revenue.")

if __name__ == "__main__":
    run_pharmacy_system()