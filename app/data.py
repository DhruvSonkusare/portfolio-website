"""
Portfolio Data Storage
Contains all portfolio information including projects, skills, and experience.
"""

PORTFOLIO_DATA = {
    'projects': [
        {
            'title': 'Mini LLM Model using RNN',
            'category': 'NLP',
            'description': 'Built a Recurrent Neural Network model using LSTM approach for text generation. Achieved 90% accuracy on the training dataset.',
            'tags': ['Python', 'TensorFlow', 'Keras', 'LSTM', 'RNN'],
            'metrics': {'Accuracy': '90%', 'Model': 'LSTM', 'Framework': 'Keras'},
            'github': 'https://github.com/DhruvSonkusare'
        },
        {
            'title': 'Fake News Detection using RNN',
            'category': 'NLP',
            'description': 'Developed a Recurrent Neural Network model to classify news articles as real or fake. Trained on Kaggle dataset.',
            'tags': ['Python', 'TensorFlow', 'Keras', 'RNN', 'Pandas'],
            'metrics': {'Accuracy': '98%', 'Dataset': 'Kaggle', 'Type': 'Binary'},
            'github': 'https://github.com/DhruvSonkusare'
        },
        {
            'title': 'Grape Wine Image Classification',
            'category': 'Deep Learning',
            'description': 'Designed and built a CNN from scratch using Keras API. Trained on grape wine dataset with systematic hyperparameter tuning.',
            'tags': ['Python', 'TensorFlow', 'Keras', 'CNN', 'PIL'],
            'metrics': {'Accuracy': '69.6%', 'Model': 'CNN', 'Approach': 'Scratch'},
            'github': 'https://github.com/DhruvSonkusare'
        },
        {
            'title': 'Real-Time Face Recognition',
            'category': 'Computer Vision',
            'description': 'Developed a real-time face recognition system using OpenCV and LBPH algorithm with confidence threshold tuning.',
            'tags': ['Python', 'OpenCV', 'LBPH', 'Haar Cascades'],
            'metrics': {'Type': 'Real-time', 'Algorithm': 'LBPH', 'Robust': 'Yes'},
            'github': 'https://github.com/DhruvSonkusare'
        },
        {
            'title': 'Cancer Prediction System',
            'category': 'Machine Learning',
            'description': 'Built a predictive model to forecast cancer severity, treatment costs, and patient survival years using labeled medical data.',
            'tags': ['Python', 'Sklearn', 'Pandas', 'NumPy', 'Joblib'],
            'metrics': {'Predictions': '3', 'Type': 'Regression', 'Library': 'Sklearn'},
            'github': 'https://github.com/DhruvSonkusare'
        },
        {
            'title': 'Wine Clustering Analysis',
            'category': 'Machine Learning',
            'description': 'Implemented multiple clustering algorithms (K-means, DBSCAN, Hierarchical) on unlabeled wine dataset.',
            'tags': ['Python', 'Sklearn', 'Pandas', 'Clustering'],
            'metrics': {'Algorithms': '3', 'Type': 'Clustering', 'Output': 'Labels'},
            'github': 'https://github.com/DhruvSonkusare'
        }
    ],
    'skills': {
        'Languages': ['Python', 'Java', 'C', 'C++', 'JavaScript'],
        'Deep Learning': ['TensorFlow', 'Keras', 'RNN', 'LSTM', 'CNN'],
        'ML & Data Science': ['Scikit-learn', 'NumPy', 'Pandas', 'Matplotlib'],
        'Computer Vision': ['OpenCV', 'Image Classification', 'Face Recognition'],
        'Development': ['SpringBoot', 'REST API', 'UI Concepts', 'Flask'],
        'Databases & Tools': ['SQL', 'Oracle', 'Teradata', 'Linux', 'Excel'],
        'Cloud & Big Data': ['AWS', 'Distributed Systems', 'Containerization']
    },
    'experiences': [
        {
            'title': 'Data Science Intern',
            'company': 'Codec Technologies',
            'date': 'Aug 2024 – Nov 2024',
            'points': [
                'Learned Data Cleaning, Preprocessing, and Market analysis for Finance sector data',
                'Gained exposure to Distributed Systems and Big Data in cloud environments',
                'Assisted in reviewing datasets to drive business growth and preparing status reports'
            ]
        },
        {
            'title': 'Data Science with Python',
            'company': 'Main Flow Services and Technologies Pvt Ltd.',
            'date': 'Aug 2024 – Nov 2024',
            'points': [
                'Completed tasks involving Data Cleaning, Manipulation, and BI Visualization with Python',
                'Performed Clustering and Regression on provided data to support Product development',
                'Contributed to exploratory data analysis following Agile development practices'
            ]
        },
        {
            'title': 'Intern',
            'company': 'KP Solutions, India',
            'date': 'Jan 2025 – Mar 2025',
            'points': [
                'Developed Convolutional Neural Networks (CNN) for Vision-based anomaly detection',
                'Collected, cleaned, and labelled data ensuring data Security and Compliance',
                'Assisted in REST API integration and model workflow documentation'
            ]
        }
    ],
    'certifications': [
        {'org': 'NVIDIA', 'title': 'Generative AI Explained'},
        {'org': 'AWS', 'title': 'Machine Learning Plan'},
        {'org': 'TCS iON', 'title': 'Career Edge - Young Professional'},
        {'org': 'IBM', 'title': 'Customer Care in the Age of Generative AI'},
        {'org': 'KP Solutions', 'title': 'C/C++, Java, Full Stack Development'}
    ]
}