A Machine Learning project built with Python that predicts whether an internship offer is real or fake based on the text of the internship message.

Features
Detects fake internship offers
Identifies suspicious keywords
Uses Machine Learning for classification
Simple command-line interface
Easy to train with new data
Technologies Used
Python
Pandas
Scikit-learn
CountVectorizer
Multinomial Naive Bayes
Project Structure

Fake-Internship-Detector/

├── detector.py

├── internships.csv

└── README.md

Installation

Install the required libraries:

pip install pandas

pip install scikit-learn

Dataset

The dataset contains examples of:

Real internship offers
Fake internship/scam offers

Example:

"Google Software Engineering Internship" → Real
"Pay registration fee and get internship" → Fake
Run the Project

python detector.py

Example Output

Enter internship message:

Pay registration fee and get internship

Prediction: fake

Future Improvements
Larger training dataset
Web application using Flask
AI-powered scam detection
Confidence score for predictions
Resume and internship verification
Author

Sofiya
