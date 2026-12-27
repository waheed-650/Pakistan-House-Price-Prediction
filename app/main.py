
import sys
from pathlib import Path

import joblib
import pandas as pd

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QFrame, QStackedWidget,
    QGridLayout, QComboBox, QLineEdit, QMessageBox,
    QScrollArea, QCompleter
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QIntValidator, QDoubleValidator


def get_resource_path(relative_path):
    """Get the correct path in development and packaged applications."""

    if getattr(sys, "frozen", False):
        base_path = Path(sys._MEIPASS)
    else:
        base_path = Path(__file__).resolve().parent.parent

    return base_path / relative_path


# Import application pages
try:
    from .analytics_page import PropertyAnalyticsPage
    from .about_page import AboutProjectPage
except ImportError:
    from analytics_page import PropertyAnalyticsPage
    from about_page import AboutProjectPage


class HousePriceApp(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Pakistan Real Estate Analytics & House Price Prediction"
        )
        self.resize(1250, 850)
        self.setMinimumSize(1050, 700)

        # Load trained model
        self.model_path = get_resource_path(
            Path("models") / "house_price_model.pkl"
        )

        self.model = None
        self.model_error = None

        try:
            self.model = joblib.load(self.model_path)
            print("House price prediction model loaded successfully!")

        except Exception as error:
            self.model_error = str(error)
            print("Model loading error:", error)

        # Load locality coordinates database
        self.location_data_path = get_resource_path(
            Path("data") / "location_coordinates.csv"
        )

        self.location_data = None
        self.location_data_error = None

        try:
            self.location_data = pd.read_csv(
                self.location_data_path
            )

            self.location_data["city"] = (
                self.location_data["city"].astype(str).str.strip()
            )

            self.location_data["location"] = (
                self.location_data["location"].astype(str).str.strip()
            )

            print(
                "Location database loaded successfully:",
                len(self.location_data),
                "localities"
            )

        except Exception as error:
            self.location_data_error = str(error)
            print("Location database loading error:", error)

        # Application styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3f6f4;
            }

            QLabel {
                color: #26332b;
            }

            QPushButton {
                background-color: #14532d;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px;
                font-size: 14px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #217443;
            }

            QPushButton:checked {
                background-color: #d1ead9;
                color: #14532d;
                font-weight: bold;
            }

            QLineEdit {
                background-color: #f8faf8;
                border: 1px solid #cbd5ce;
                border-radius: 5px;
                padding: 3px 8px;
                font-size: 13px;
            }

            QComboBox {
                background-color: #f8faf8;
                border: 1px solid #cbd5ce;
                border-radius: 5px;
                padding: 2px 8px;
                font-size: 13px;
            }

            QComboBox::drop-down {
                width: 25px;
                border: none;
            }

            QScrollArea {
                border: none;
                background-color: white;
            }

            QScrollArea QWidget {
                background-color: white;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(18, 18, 18, 18)
        main_layout.setSpacing(15)

        # Pakistan banner
        self.banner_label = QLabel()
        self.banner_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.banner_label.setFixedHeight(220)
        self.banner_label.setStyleSheet("""
            background-color: #e5eee8;
            border-radius: 10px;
        """)

        banner_path = get_resource_path(
            Path("app") / "assets" / "pakistan_banner.png"
        )

        self.banner_pixmap = QPixmap(str(banner_path))

        if self.banner_pixmap.isNull():
            self.banner_label.setText(
                "Pakistan banner not found. Check app/assets/"
                "pakistan_banner.png"
            )

        main_layout.addWidget(self.banner_label)

        # Dashboard area
        dashboard_layout = QHBoxLayout()
        dashboard_layout.setSpacing(15)
        main_layout.addLayout(dashboard_layout, stretch=1)

        # Sidebar
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-radius: 10px;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(12, 20, 12, 20)
        sidebar_layout.setSpacing(12)

        menu_title = QLabel("MAIN MENU")
        menu_title.setStyleSheet("""
            font-size: 13px;
            font-weight: bold;
            color: #777777;
            padding: 5px;
        """)
        sidebar_layout.addWidget(menu_title)

        self.nav_buttons = []

        menu_items = [
            "Dashboard",
            "House Price Prediction",
            "Property Analytics",
            "About Project",
        ]

        for index, item in enumerate(menu_items):
            button = QPushButton(item)
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, i=index: self.change_page(i)
            )
            sidebar_layout.addWidget(button)
            self.nav_buttons.append(button)

        sidebar_layout.addStretch()

        footer = QLabel("Pakistan Real Estate\nAnalytics")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #14532d;
            font-size: 12px;
            font-weight: bold;
        """)
        sidebar_layout.addWidget(footer)

        dashboard_layout.addWidget(sidebar)

        # Main pages
        self.pages = QStackedWidget()
        self.pages.setStyleSheet("""
            QStackedWidget {
                background-color: #ffffff;
                border-radius: 10px;
            }
        """)

        dashboard_layout.addWidget(self.pages, stretch=1)

        self.pages.addWidget(self.create_dashboard_page())
        self.pages.addWidget(self.create_prediction_page())

        # Property Analytics page
        self.analytics_page = PropertyAnalyticsPage()
        self.pages.addWidget(self.analytics_page)

        # About Project page
        self.about_page = AboutProjectPage()
        self.pages.addWidget(self.about_page)

        self.change_page(0)

        self.statusBar().showMessage(
            "Pakistan Real Estate Analytics | Ready"
        )

        self.update_banner()

    # Dashboard page
    def create_dashboard_page(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(25, 22, 25, 22)
        layout.setSpacing(16)

        title = QLabel("Dashboard Overview")
        title.setStyleSheet("""
            font-size: 25px;
            font-weight: bold;
            color: #14532d;
        """)
        layout.addWidget(title)

        subtitle = QLabel(
            "Welcome to Pakistan House Price Prediction "
            "and Real Estate Analytics."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet("font-size: 14px; color: #666666;")
        layout.addWidget(subtitle)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(12)

        for heading, value in [
            ("Supported Cities", "5"),
            ("Property Types", "7"),
            ("Model R² Score", "82.76%"),
        ]:
            card = QFrame()
            card.setMinimumHeight(95)
            card.setStyleSheet("""
                QFrame {
                    background-color: #eaf4ed;
                    border-radius: 9px;
                }
            """)

            card_layout = QVBoxLayout(card)

            heading_label = QLabel(heading)
            heading_label.setStyleSheet(
                "font-size: 12px; color: #555555;"
            )

            value_label = QLabel(value)
            value_label.setStyleSheet("""
                font-size: 25px;
                font-weight: bold;
                color: #14532d;
            """)

            card_layout.addWidget(heading_label)
            card_layout.addWidget(value_label)
            cards_layout.addWidget(card)

        layout.addLayout(cards_layout)

        section_title = QLabel("Project Features")
        section_title.setStyleSheet("""
            font-size: 19px;
            font-weight: bold;
            color: #14532d;
        """)
        layout.addWidget(section_title)

        features = [
            "House Price Prediction\nMachine Learning based price estimation",
            "Property Information\nProperty details and location selection",
            "Property Analytics\nMarket insights and visualizations",
            "Price Estimates\nPrices displayed in Pakistani Rupees (PKR)",
        ]

        features_grid = QGridLayout()
        features_grid.setSpacing(12)

        for index, feature in enumerate(features):
            feature_card = QFrame()
            feature_card.setMinimumHeight(90)
            feature_card.setStyleSheet("""
                QFrame {
                    background-color: #eaf4ed;
                    border-radius: 9px;
                }
            """)

            feature_layout = QVBoxLayout(feature_card)
            feature_layout.setContentsMargins(12, 10, 12, 10)

            feature_label = QLabel(feature)
            feature_label.setWordWrap(True)
            feature_label.setStyleSheet("""
                font-size: 13px;
                color: #14532d;
                font-weight: bold;
            """)

            feature_layout.addWidget(feature_label)
            features_grid.addWidget(
                feature_card, index // 2, index % 2
            )

        layout.addLayout(features_grid)
        layout.addStretch()

        return page

    # House price prediction page
    def create_prediction_page(self):

        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(0, 0, 0, 0)

        self.prediction_scroll_area = QScrollArea()
        self.prediction_scroll_area.setWidgetResizable(True)
        self.prediction_scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        self.prediction_scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.prediction_scroll_area.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        content = QWidget()
        layout = QVBoxLayout(content)

        # Compact spacing so the result fits on screen
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(6)

        title = QLabel("House Price Prediction")
        title.setStyleSheet("""
            font-size: 23px;
            font-weight: bold;
            color: #14532d;
        """)
        layout.addWidget(title)

        subtitle = QLabel(
            "Enter the property details to estimate its market price."
        )
        subtitle.setStyleSheet("font-size: 13px; color: #666666;")
        layout.addWidget(subtitle)

        form_grid = QGridLayout()
        form_grid.setHorizontalSpacing(14)
        form_grid.setVerticalSpacing(7)
        form_grid.setContentsMargins(0, 4, 0, 4)

        self.property_type = QComboBox()
        self.property_type.addItems([
            "House",
            "Flat",
            "Upper Portion",
            "Lower Portion",
            "Farm House",
            "Room",
            "Penthouse"
        ])

        self.city = QComboBox()
        self.city.addItems([
            "Karachi",
            "Lahore",
            "Islamabad",
            "Rawalpindi",
            "Faisalabad"
        ])

        self.location = QComboBox()
        self.location.setEditable(True)
        self.location.setInsertPolicy(
            QComboBox.InsertPolicy.NoInsert
        )
        self.location.setMaxVisibleItems(12)
        self.location.lineEdit().setPlaceholderText(
            "Search locality, e.g. DHA"
        )

        self.bedrooms = QLineEdit()
        self.bedrooms.setPlaceholderText("Enter bedrooms")
        self.bedrooms.setValidator(QIntValidator(0, 30, self))

        self.baths = QLineEdit()
        self.baths.setPlaceholderText("Enter bathrooms")
        self.baths.setValidator(QIntValidator(0, 30, self))

        self.area = QLineEdit()
        self.area.setPlaceholderText("Area in Marla")
        self.area.setValidator(
            QDoubleValidator(0.1, 10000, 2, self)
        )

        self.latitude = QLineEdit()
        self.latitude.setPlaceholderText("Automatic")
        self.latitude.setReadOnly(True)

        self.longitude = QLineEdit()
        self.longitude.setPlaceholderText("Automatic")
        self.longitude.setReadOnly(True)

        fields = [
            ("Property Type", self.property_type),
            ("City", self.city),
            ("Location", self.location),
            ("Bedrooms", self.bedrooms),
            ("Bathrooms", self.baths),
            ("Area (Marla)", self.area),
            ("Latitude", self.latitude),
            ("Longitude", self.longitude),
        ]

        label_width = 112
        input_width = 190
        input_height = 32

        for index, (field_name, widget) in enumerate(fields):

            row = index // 2
            column = (index % 2) * 2

            label = QLabel(field_name)
            label.setFixedSize(label_width, input_height)
            label.setAlignment(
                Qt.AlignmentFlag.AlignLeft |
                Qt.AlignmentFlag.AlignVCenter
            )
            label.setStyleSheet("""
                font-size: 12px;
                font-weight: bold;
                color: #355b43;
                padding: 0px;
            """)

            widget.setFixedSize(input_width, input_height)

            form_grid.addWidget(
                label, row, column,
                Qt.AlignmentFlag.AlignVCenter
            )

            form_grid.addWidget(
                widget, row, column + 1,
                Qt.AlignmentFlag.AlignVCenter
            )

        form_grid.setColumnMinimumWidth(0, label_width)
        form_grid.setColumnMinimumWidth(2, label_width)
        form_grid.setColumnMinimumWidth(1, input_width)
        form_grid.setColumnMinimumWidth(3, input_width)

        layout.addLayout(form_grid)

        self.city.currentTextChanged.connect(
            self.update_province
        )

        self.city.currentTextChanged.connect(
            self.update_location_options
        )

        self.location.currentTextChanged.connect(
            self.update_coordinates
        )

        province_layout = QHBoxLayout()
        province_layout.setContentsMargins(0, 0, 0, 0)
        province_layout.setSpacing(8)

        province_label = QLabel("Province:")
        province_label.setStyleSheet(
            "font-size: 12px; font-weight: bold;"
        )

        self.province = QLabel("Punjab")
        self.province.setStyleSheet("""
            font-size: 13px;
            font-weight: bold;
            color: #14532d;
            padding: 2px;
        """)

        province_layout.addWidget(province_label)
        province_layout.addWidget(self.province)
        province_layout.addStretch()

        layout.addLayout(province_layout)

        # Prediction result
        self.prediction_result = QLabel(
            "Your estimated property price will appear here."
        )
        self.prediction_result.setFixedHeight(76)
        self.prediction_result.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.prediction_result.setWordWrap(True)
        self.prediction_result.setStyleSheet("""
            background-color: #eaf4ed;
            color: #14532d;
            font-size: 14px;
            font-weight: bold;
            border-radius: 7px;
            padding: 6px;
        """)

        layout.addWidget(self.prediction_result)

        predict_button = QPushButton("Predict House Price")
        predict_button.setFixedHeight(40)
        predict_button.setStyleSheet("""
            QPushButton {
                background-color: #14532d;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 7px;
                border-radius: 7px;
                text-align: center;
            }
            QPushButton:hover {
                background-color: #217443;
            }
        """)

        predict_button.clicked.connect(self.predict_house_price)
        layout.addWidget(predict_button)

        layout.addStretch()

        self.prediction_scroll_area.setWidget(content)
        page_layout.addWidget(self.prediction_scroll_area)

        self.update_province(self.city.currentText())
        self.update_location_options(self.city.currentText())

        return page

    # Update province automatically
    def update_province(self, city):

        provinces = {
            "Karachi": "Sindh",
            "Lahore": "Punjab",
            "Islamabad": "Islamabad Capital",
            "Rawalpindi": "Punjab",
            "Faisalabad": "Punjab",
        }

        self.province.setText(provinces.get(city, ""))

    # Update locality dropdown when city changes
    def update_location_options(self, city):

        self.location.blockSignals(True)

        self.location.clear()
        self.latitude.clear()
        self.longitude.clear()

        self.location.blockSignals(False)

        if self.location_data is None:
            self.location.lineEdit().setPlaceholderText(
                "Location database unavailable"
            )
            return

        city_locations = self.location_data[
            self.location_data["city"].str.casefold()
            == city.casefold()
        ]

        localities = sorted(
            city_locations["location"].dropna().unique().tolist(),
            key=str.casefold
        )

        self.location.addItems(localities)
        self.location.setCurrentIndex(-1)

        self.location.lineEdit().clear()
        self.location.lineEdit().setPlaceholderText(
            f"Search {city} localities..."
        )

        completer = QCompleter(localities, self.location)
        completer.setCaseSensitivity(
            Qt.CaseSensitivity.CaseInsensitive
        )
        completer.setFilterMode(
            Qt.MatchFlag.MatchContains
        )
        completer.setCompletionMode(
            QCompleter.CompletionMode.PopupCompletion
        )

        self.location.setCompleter(completer)

        self.statusBar().showMessage(
            f"{len(localities)} localities available in {city}."
        )

    # Automatically fill latitude and longitude
    def update_coordinates(self, locality):

        self.latitude.clear()
        self.longitude.clear()

        if not locality.strip() or self.location_data is None:
            return

        city = self.city.currentText()

        matches = self.location_data[
            (
                self.location_data["city"].str.casefold()
                == city.casefold()
            )
            &
            (
                self.location_data["location"].str.casefold()
                == locality.strip().casefold()
            )
        ]

        if matches.empty:
            return

        selected = matches.iloc[0]

        self.latitude.setText(
            f"{float(selected['latitude']):.6f}"
        )

        self.longitude.setText(
            f"{float(selected['longitude']):.6f}"
        )

        self.statusBar().showMessage(
            f"Coordinates loaded for {locality}."
        )

    # Machine learning prediction
    def predict_house_price(self):

        if self.model is None:
            QMessageBox.critical(
                self,
                "Model Loading Error",
                "The trained model could not be loaded.\n\n"
                f"Expected file:\n{self.model_path}\n\n"
                f"Error:\n{self.model_error}"
            )
            return

        if self.location_data is None:
            QMessageBox.critical(
                self,
                "Location Database Error",
                "The locality database could not be loaded.\n\n"
                f"Expected file:\n{self.location_data_path}\n\n"
                f"Error:\n{self.location_data_error}"
            )
            return

        required_fields = {
            "Location": self.location,
            "Bedrooms": self.bedrooms,
            "Bathrooms": self.baths,
            "Area": self.area,
        }

        for field_name, widget in required_fields.items():

            if isinstance(widget, QComboBox):
                value = widget.currentText().strip()
            else:
                value = widget.text().strip()

            if not value:
                QMessageBox.warning(
                    self,
                    "Missing Information",
                    f"Please enter or select {field_name}."
                )
                widget.setFocus()
                return

        if not self.latitude.text() or not self.longitude.text():
            QMessageBox.warning(
                self,
                "Select a Valid Locality",
                "Please select a locality from the dropdown suggestions.\n\n"
                "Latitude and longitude will then fill automatically."
            )
            self.location.setFocus()
            return

        try:
            property_details = {
                "property_type": self.property_type.currentText(),
                "city": self.city.currentText(),
                "province_name": self.province.text(),
                "location": self.location.currentText().strip(),
                "latitude": float(self.latitude.text()),
                "longitude": float(self.longitude.text()),
                "bedrooms": float(self.bedrooms.text()),
                "baths": float(self.baths.text()),
                "area_marla": float(self.area.text()),
            }

            feature_columns = [
                "property_type",
                "city",
                "province_name",
                "location",
                "latitude",
                "longitude",
                "bedrooms",
                "baths",
                "area_marla",
            ]

            property_df = pd.DataFrame(
                [property_details],
                columns=feature_columns
            )

            predicted_price = float(
                self.model.predict(property_df)[0]
            )

            if predicted_price < 0:
                raise ValueError(
                    "The model returned a negative price. "
                    "Please check the property details."
                )

            crore = predicted_price / 10_000_000
            lakh = predicted_price / 100_000

            self.prediction_result.setText(
                "ESTIMATED PROPERTY PRICE\n"
                f"PKR {predicted_price:,.0f}\n"
                f"Approximately {crore:.2f} Crore "
                f"({lakh:.2f} Lakh)"
            )

            # Automatically bring the result into view
            self.prediction_scroll_area.ensureWidgetVisible(
                self.prediction_result,
                0,
                10
            )

            self.statusBar().showMessage(
                "House price prediction completed successfully."
            )

        except ValueError as error:
            QMessageBox.warning(
                self,
                "Invalid Input",
                str(error)
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Prediction Error",
                "An error occurred while predicting the house price.\n\n"
                f"Details: {error}"
            )

    # Navigation
    def change_page(self, index):

        self.pages.setCurrentIndex(index)

        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)

    # Window resizing
    def resizeEvent(self, event):

        super().resizeEvent(event)
        self.update_banner()

    # Banner scaling
    def update_banner(self):

        if not self.banner_pixmap.isNull():
            scaled = self.banner_pixmap.scaled(
                self.banner_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            self.banner_label.setPixmap(scaled)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = HousePriceApp()
    window.show()

    sys.exit(app.exec())
