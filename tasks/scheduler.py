# tasks/scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
from providers.mock import MockDividends, MockQuotes
from bd import create_app, db
from models.dividend import Dividend
from models.price import PriceDaily
from datetime import date

def sync_dividends_job():
    app = create_app()
    with app.app_context():
        prov = MockDividends()
        for t in ["PETR4","VALE3","ITUB4"]:
            for d in prov.dividends(t):
                # upsert simples (exemplo)
                if not Dividend.query.filter_by(ticker=t, pay_date=d["pay_date"]).first():
                    db.session.add(Dividend(
                        ticker=t, type=d["type"], amount_per_share=d["amount"],
                        date_com=d["date_com"], date_ex=d["date_ex"], pay_date=d["pay_date"]
                    ))
        db.session.commit()

def start_scheduler():
    sched = BackgroundScheduler(timezone="America/Sao_Paulo")
    sched.add_job(sync_dividends_job, "cron", hour=7, minute=5)
    sched.start()
