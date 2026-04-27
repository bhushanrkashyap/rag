#!/usr/bin/env python3
import csv
from pathlib import Path

MOCK_JUDGMENTS = [
    {
        "case_number": "AIR 1950 SC 27",
        "year": 1950,
        "petitioner": "State of Madras",
        "respondent": "Champakam Dorairajan",
        "outcome": "ALLOWED",
        "judgment": "The fundamental rights guaranteed under the Constitution cannot be abridged by any law. The state cannot discriminate on grounds of caste or religion in matters of public employment. Article 16 ensures equal opportunity for all citizens."
    },
    {
        "case_number": "AIR 1952 SC 69",
        "year": 1952,
        "petitioner": "Bhagwati",
        "respondent": "Bombay State",
        "outcome": "DISMISSED",
        "judgment": "The state has the power to impose reasonable restrictions on fundamental rights. The right to freedom of speech can be restricted on grounds of public order and morality. This is a valid exercise of state power."
    },
    {
        "case_number": "AIR 1962 SC 81",
        "year": 1962,
        "petitioner": "Golak Nath",
        "respondent": "State of Punjab",
        "outcome": "ALLOWED",
        "judgment": "Fundamental rights are sacrosanct and cannot be amended by the state. Article 13 protects citizens from discriminatory laws. The parliament cannot amend fundamental rights without consent of the people."
    },
    {
        "case_number": "AIR 1978 SC 597",
        "year": 1978,
        "petitioner": "Indira Nehru Gandhi",
        "respondent": "Raj Narain",
        "outcome": "DISMISSED",
        "judgment": "The election of the Prime Minister is valid. The court cannot interfere in political matters. Electoral disputes fall under constitutional provisions and must be resolved through proper channels."
    },
    {
        "case_number": "AIR 1997 SC 1228",
        "year": 1997,
        "petitioner": "Justice K.S. Puttaswamy",
        "respondent": "Union of India",
        "outcome": "ALLOWED",
        "judgment": "The right to privacy is a fundamental right under Article 21. The state cannot arbitrarily interfere in personal matters. Surveillance and data collection must be reasonable and proportionate."
    },
    {
        "case_number": "AIR 2017 SC 745",
        "year": 2017,
        "petitioner": "K.S. Puttaswamy",
        "respondent": "Union of India",
        "outcome": "ALLOWED",
        "judgment": "Right to privacy is a constitutionally protected right flowing from Article 21. The fundamental right to privacy is implicit in the right to life and personal liberty. Aadhar scheme must respect privacy principles."
    },
    {
        "case_number": "SCC 2015 234",
        "year": 2015,
        "petitioner": "Various NGOs",
        "respondent": "Ministry of Environment",
        "outcome": "PARTLY_ALLOWED",
        "judgment": "Environmental protection is a fundamental duty under Article 51-A. The state must balance development with environmental conservation. Forests have intrinsic value and cannot be blindly exploited for commercial purposes."
    },
    {
        "case_number": "AIR 2020 SC 890",
        "year": 2020,
        "petitioner": "Citizens' Rights Association",
        "respondent": "Central Government",
        "outcome": "ALLOWED",
        "judgment": "Freedom of speech is a cornerstone of democracy. Reasonable restrictions must be narrowly tailored. The sedition law must be applied sparingly and only when there is direct incitement to violence."
    },
    {
        "case_number": "AIR 1998 SC 123",
        "year": 1998,
        "petitioner": "Suresh Kumar Verma",
        "respondent": "Govt of Haryana",
        "outcome": "ALLOWED",
        "judgment": "The right to education is fundamental. The state cannot deny education on any discriminatory grounds. Article 21-A guarantees free and compulsory education to all children up to age 14."
    },
    {
        "case_number": "AIR 2003 SC 567",
        "year": 2003,
        "petitioner": "Advocates on Rotation Basis v. State of India",
        "respondent": "Union of India",
        "outcome": "DISMISSED",
        "judgment": "Bail is a right, not a concession. However, conditions can be imposed to ensure attendance and prevent tampering with evidence. Bail conditions must be reasonable and proportionate to the offense."
    },
]


def create_mock_dataset():
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    csv_file = data_dir / "mock_judgments.csv"
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ["case_number", "year", "petitioner", "respondent", "outcome", "judgment"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for judgment in MOCK_JUDGMENTS:
            writer.writerow(judgment)


if __name__ == "__main__":
    create_mock_dataset()
