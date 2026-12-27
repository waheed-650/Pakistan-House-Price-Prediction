
from pathlib import Path
import sys

import pandas as pd

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
    QScrollArea,
    QSizePolicy,
)

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


def get_resource_path(relative_path):
    """Find bundled resources or files in the development project."""
    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent.parent

    return base_path / relative_path


class ChartCard(QFrame):
    """Reusable card containing a Matplotlib chart."""

    def __init__(self, title, figure):
        super().__init__()

        self.setObjectName("chartCard")
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        heading = QLabel(title)
        heading.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #17365D;
        """)

        self.canvas = FigureCanvasQTAgg(figure)
        self.canvas.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self.canvas.setMinimumHeight(280)
        self.canvas.setFocusPolicy(Qt.FocusPolicy.NoFocus)

        layout.addWidget(heading)
        layout.addWidget(self.canvas, 1)

        self.setStyleSheet("""
            QFrame#chartCard {
                background-color: white;
                border: 1px solid #DCE3EA;
                border-radius: 12px;
            }
        """)


class PropertyAnalyticsPage(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("propertyAnalyticsPage")

        self.data_path = get_resource_path(
            Path("data") / "Property.csv"
        )

        self.df = self.load_data()
        self.setup_ui()

    def load_data(self):
        """Load only the columns required for analytics."""

        if not self.data_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.data_path}"
            )

        df = pd.read_csv(
            self.data_path,
            sep=";",
            usecols=[
                "purpose",
                "price",
                "city",
                "property_type"
            ]
        )

        df["price"] = pd.to_numeric(
            df["price"],
            errors="coerce"
        )

        df = df[
            (df["purpose"] == "For Sale")
            & (df["price"] > 0)
        ].copy()

        df = df.dropna(
            subset=["price", "city", "property_type"]
        )

        return df

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(10)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)

        self.scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.scroll.verticalScrollBar().setSingleStep(25)
        self.scroll.setAlignment(Qt.AlignmentFlag.AlignTop)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(5, 5, 5, 15)
        content_layout.setSpacing(16)

        self.scroll.setWidget(content)
        main_layout.addWidget(self.scroll)

        heading = QLabel("Pakistan Real Estate Analytics")
        heading.setStyleSheet("""
            font-size: 25px;
            font-weight: bold;
            color: #17365D;
        """)

        subtitle = QLabel(
            "Real estate market insights based on property listings."
        )
        subtitle.setStyleSheet("""
            font-size: 13px;
            color: #68778A;
        """)

        content_layout.addWidget(heading)
        content_layout.addWidget(subtitle)

        summary_layout = QGridLayout()
        summary_layout.setSpacing(12)

        total_properties = len(self.df)
        total_cities = self.df["city"].nunique()
        total_types = self.df["property_type"].nunique()
        average_price = self.df["price"].mean() / 10000000

        summary_items = [
            ("Total Sale Properties", f"{total_properties:,}"),
            ("Supported Cities", str(total_cities)),
            ("Property Types", str(total_types)),
            ("Average Listing Price", f"{average_price:.2f} Crore"),
        ]

        self.summary_cards = []

        for index, (title, value) in enumerate(summary_items):

            card = QFrame()
            card.setObjectName("summaryCard")
            card.setMinimumHeight(100)
            card.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(15, 12, 15, 12)

            title_label = QLabel(title)
            title_label.setStyleSheet("""
                font-size: 13px;
                color: #607080;
            """)

            value_label = QLabel(value)
            value_label.setStyleSheet("""
                font-size: 22px;
                font-weight: bold;
                color: #137547;
            """)

            card_layout.addWidget(title_label)
            card_layout.addWidget(value_label)
            card_layout.addStretch()

            card.setStyleSheet("""
                QFrame#summaryCard {
                    background-color: white;
                    border: 1px solid #DCE3EA;
                    border-radius: 10px;
                }
            """)

            summary_layout.addWidget(
                card, index // 2, index % 2
            )

            self.summary_cards.append(card)

        summary_layout.setColumnStretch(0, 1)
        summary_layout.setColumnStretch(1, 1)

        content_layout.addLayout(summary_layout)

        charts_layout = QGridLayout()
        charts_layout.setSpacing(14)

        charts = [
            (
                "Average Property Price by City",
                self.create_city_price_chart()
            ),
            (
                "Property Listings by City",
                self.create_city_distribution_chart()
            ),
            (
                "Property Distribution by Type",
                self.create_type_distribution_chart()
            ),
            (
                "Average Price by Property Type",
                self.create_type_price_chart()
            ),
        ]

        self.chart_cards = []

        for index, (title, figure) in enumerate(charts):

            card = ChartCard(title, figure)

            charts_layout.addWidget(
                card, index // 2, index % 2
            )

            self.chart_cards.append(card)

        charts_layout.setColumnStretch(0, 1)
        charts_layout.setColumnStretch(1, 1)

        content_layout.addLayout(charts_layout)

        self.setStyleSheet("""
            QWidget#propertyAnalyticsPage {
                background-color: #F3F6FA;
            }
        """)

    def create_figure(self):
        """Create a lightweight chart figure."""

        figure = Figure(figsize=(5, 2.8), dpi=85)
        figure.set_facecolor("white")
        return figure

    def create_city_price_chart(self):

        data = (
            self.df.groupby("city")["price"]
            .mean()
            .sort_values(ascending=True)
            / 10000000
        )

        fig = self.create_figure()
        ax = fig.add_subplot(111)

        ax.barh(data.index, data.values)
        ax.set_xlabel("Average Price (Crore PKR)")
        ax.set_title("City-wise Average Prices")
        ax.grid(axis="x", alpha=0.2)

        fig.tight_layout()
        return fig

    def create_city_distribution_chart(self):

        data = self.df["city"].value_counts()

        fig = self.create_figure()
        ax = fig.add_subplot(111)

        ax.bar(data.index, data.values)
        ax.set_ylabel("Number of Properties")
        ax.set_title("Property Listings by City")
        ax.tick_params(axis="x", rotation=20)
        ax.grid(axis="y", alpha=0.2)

        fig.tight_layout()
        return fig

    def create_type_distribution_chart(self):

        data = self.df["property_type"].value_counts()

        fig = self.create_figure()
        ax = fig.add_subplot(111)

        wedges, _ = ax.pie(
            data.values,
            labels=None,
            startangle=90,
            radius=0.82,
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 1
            }
        )

        total = data.sum()

        legend_labels = [
            f"{name}: {value / total * 100:.1f}%"
            for name, value in data.items()
        ]

        ax.set_title("Property Types Distribution", pad=8)

        ax.legend(
            wedges,
            legend_labels,
            title="Property Types",
            loc="center left",
            bbox_to_anchor=(1.0, 0.5),
            fontsize=8,
            title_fontsize=9,
            frameon=False
        )

        fig.subplots_adjust(
            left=0.02,
            right=0.68,
            top=0.86,
            bottom=0.06
        )

        return fig

    def create_type_price_chart(self):

        data = (
            self.df.groupby("property_type")["price"]
            .mean()
            .sort_values(ascending=True)
            / 10000000
        )

        fig = self.create_figure()
        ax = fig.add_subplot(111)

        ax.barh(data.index, data.values)
        ax.set_xlabel("Average Price (Crore PKR)")
        ax.set_title("Property Type-wise Average Prices")
        ax.grid(axis="x", alpha=0.2)

        fig.tight_layout()
        return fig
