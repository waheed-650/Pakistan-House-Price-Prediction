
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


class InfoCard(QFrame):
    """Reusable information card."""

    def __init__(self, title, description):
        super().__init__()

        self.setObjectName("infoCard")
        self.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(9)

        heading = QLabel(title)
        heading.setWordWrap(True)
        heading.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
            color: #14532d;
        """)

        body = QLabel(description)
        body.setWordWrap(True)
        body.setStyleSheet("""
            font-size: 13px;
            color: #26352C;
            line-height: 1.5;
        """)

        layout.addWidget(heading)
        layout.addWidget(body)
        layout.addStretch()

        self.setStyleSheet("""
            QFrame#infoCard {
                background-color: white;
                border: 1px solid #DCE3EA;
                border-radius: 11px;
            }
        """)


class AboutProjectPage(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("aboutProjectPage")
        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(5, 5, 5, 15)
        layout.setSpacing(18)

        scroll.setWidget(content)
        main_layout.addWidget(scroll)

        # Main heading
        title = QLabel("About the Project")
        title.setStyleSheet("""
            font-size: 27px;
            font-weight: bold;
            color: #14532d;
        """)

        subtitle = QLabel(
            "Pakistan House Price Prediction & Real Estate Analytics"
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet("""
            font-size: 15px;
            color: #45515F;
        """)

        layout.addWidget(title)
        layout.addWidget(subtitle)

        # Project overview
        overview = QFrame()
        overview.setObjectName("overviewCard")

        overview_layout = QVBoxLayout(overview)
        overview_layout.setContentsMargins(20, 18, 20, 18)
        overview_layout.setSpacing(10)

        overview_title = QLabel("Project Overview")
        overview_title.setStyleSheet("""
            font-size: 19px;
            font-weight: bold;
            color: #14532d;
        """)

        overview_text = QLabel(
            "This project is a Machine Learning-based real estate "
            "application developed to estimate residential property "
            "sale prices in Pakistan. It combines a house price "
            "prediction system with an interactive analytics dashboard "
            "to provide useful insights into the property market."
        )
        overview_text.setWordWrap(True)
        overview_text.setStyleSheet("""
            font-size: 14px;
            color: #26352C;
        """)

        overview_layout.addWidget(overview_title)
        overview_layout.addWidget(overview_text)

        overview.setStyleSheet("""
            QFrame#overviewCard {
                background-color: #EAF4ED;
                border-radius: 11px;
                border: 1px solid #D4E6D9;
            }
        """)

        layout.addWidget(overview)

        # Project information cards
        section_title = QLabel("Project Information")
        section_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #14532d;
        """)

        layout.addWidget(section_title)

        information = [
            (
                "Dataset",
                "The project uses Pakistani real estate listing data. "
                "After filtering for valid sale listings, 127,016 "
                "property records are used for the analytics."
            ),
            (
                "Machine Learning Model",
                "A Random Forest Regression model is used to estimate "
                "property sale prices based on property characteristics "
                "and geographical information."
            ),
            (
                "Data Preprocessing",
                "The preprocessing pipeline handles missing values, "
                "categorical variables and numerical features. "
                "One-hot encoding is used for categorical data."
            ),
            (
                "Model Evaluation",
                "The selected model achieved an R² score of approximately "
                "82.76% on the test dataset."
            ),
            (
                "Price Prediction",
                "Users can select a property type, city and locality, "
                "then enter bedrooms, bathrooms and area in Marla. "
                "Geographical coordinates are filled automatically."
            ),
            (
                "Property Analytics",
                "The analytics dashboard presents city-wise average "
                "prices, property listings, property-type distribution "
                "and average prices by property type."
            ),
        ]

        cards_layout = QGridLayout()
        cards_layout.setSpacing(14)

        self.info_cards = []

        for index, (heading, description) in enumerate(information):

            card = InfoCard(heading, description)

            cards_layout.addWidget(
                card,
                index // 2,
                index % 2
            )

            self.info_cards.append(card)

        cards_layout.setColumnStretch(0, 1)
        cards_layout.setColumnStretch(1, 1)

        layout.addLayout(cards_layout)

        # Technologies
        technology_title = QLabel("Technologies Used")
        technology_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #14532d;
        """)

        layout.addWidget(technology_title)

        technology_text = QLabel(
            "Python  |  Pandas  |  NumPy  |  Scikit-learn  |  "
            "Joblib  |  Matplotlib  |  PySide6"
        )
        technology_text.setWordWrap(True)
        technology_text.setStyleSheet("""
            background-color: white;
            border: 1px solid #DCE3EA;
            border-radius: 9px;
            padding: 16px;
            font-size: 13px;
            font-weight: bold;
            color: #26352C;
        """)

        layout.addWidget(technology_text)

        # Supported locations
        location_title = QLabel("Supported Cities")
        location_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #14532d;
        """)

        layout.addWidget(location_title)

        location_text = QLabel(
            "Karachi  |  Lahore  |  Islamabad  |  "
            "Rawalpindi  |  Faisalabad"
        )
        location_text.setWordWrap(True)
        location_text.setStyleSheet("""
            background-color: white;
            border: 1px solid #DCE3EA;
            border-radius: 9px;
            padding: 16px;
            font-size: 14px;
            color: #26352C;
        """)

        layout.addWidget(location_text)

        # Footer
        footer = QLabel(
            "Pakistan House Price Prediction & Real Estate Analytics\n"
            "Machine Learning | Data Analytics | Python"
        )

        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        footer.setStyleSheet("""
            color: #45515F;
            font-size: 12px;
            padding: 15px;
        """)

        layout.addWidget(footer)

        self.setStyleSheet("""
            QWidget#aboutProjectPage {
                background-color: #F3F6FA;
            }
        """)
