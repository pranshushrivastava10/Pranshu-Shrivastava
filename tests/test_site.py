"""CI checks for the portfolio site."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text()


def test_identity_and_sections():
    for text in ["Pranshu Shrivastava", "Senior Data Analyst",
                 'id="projects"', 'id="skills"', 'id="experience"',
                 'id="services"', 'id="contact"']:
        assert text in HTML


def test_all_six_dashboards_linked():
    for slug in ["paypal-fintech-forecasting-ml",
                 "healthcare-revenue-operations-analytics",
                 "Awesome_Chocolates_Sales", "Sales_Analysis",
                 "Music_Store_Analyst", "Diabetes-Prediction"]:
        assert f"github.io/{slug}/dashboard/" in HTML


def test_no_outdated_facts():
    assert "Gurugram" not in HTML
    assert "Open to UAE" not in HTML and "UAE, Europe" not in HTML
    assert "pranshu.shrivastava15@gmail.com" not in HTML


def test_assets_exist():
    assert (ROOT / "style.css").stat().st_size > 500
    assert (ROOT / "images/profile.jpg").exists()
