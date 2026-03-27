import pandas as pd
import os

data = [
    # AI / Data Science
    {
        "Qualifications": "BTech Computer Science",
        "Skills": "Python, Statistics, Machine Learning",
        "Certifications": "TensorFlow Developer",
        "Interests": "Artificial Intelligence, Data Modeling",
        "Languages": "English, Python, R",
        "Subjects": "Linear Algebra, Calculus, DS & Algorithms",
        "Recommended_Skill": "Deep Learning & Neural Networks",
        "Recommended_Project": [
            "Beginner: Hand-written Digit Recognizer (MNIST)",
            "Intermediate: Image Classification using CNNs (CIFAR-10)",
            "Advanced: Custom GAN for generating synthetic images"
        ],
        "Explanation": "With your strong background in Python, Statistics, and your TensorFlow certification, diving into Deep Learning is the natural next step. It will leverage your linear algebra skills and strong interest in AI."
    },
    {
        "Qualifications": "BSc Mathematics",
        "Skills": "Python, Data Visualization, SQL",
        "Certifications": "Google Data Analytics",
        "Interests": "Data Mining, Big Data",
        "Languages": "English, Spanish",
        "Subjects": "Probability, Statistics, Databases",
        "Recommended_Skill": "Data Engineering & ETL",
        "Recommended_Project": [
            "Beginner: Automating web-scraping to local CSV",
            "Intermediate: Building a Real-Time Data Pipeline using Apache Kafka",
            "Advanced: Cloud-native Data Warehouse architecture on AWS"
        ],
        "Explanation": "Your math foundation paired with SQL and Data Analytics certification makes you perfect for Data Engineering. You already understand the data; now you can learn to build the infrastructure that houses it."
    },
    # Web Development
    {
        "Qualifications": "BCA / MCA",
        "Skills": "HTML, CSS, JavaScript",
        "Certifications": "FreeCodeCamp Responsive Web Design",
        "Interests": "Creative Design, UI/UX, Web Apps",
        "Languages": "English",
        "Subjects": "Web Technologies, Human-Computer Interaction",
        "Recommended_Skill": "React.js or Vue.js Frameworks",
        "Recommended_Project": [
            "Beginner: Personal Portfolio Website with interactive animations",
            "Intermediate: Task Management App with Local Storage",
            "Advanced: E-Commerce Frontend with React, Redux, and Payment Integration"
        ],
        "Explanation": "Since you already know HTML, CSS, and JS, learning a modern framework like React will significantly boost your employability and allow you to build complex, interactive Single Page Applications."
    },
    # Healthcare
    {
        "Qualifications": "BSc Nursing / MBBS",
        "Skills": "Patient Care, CPR, Medical Terminology",
        "Certifications": "Basic Life Support (BLS)",
        "Interests": "Helping People, Medical Research, Public Health",
        "Languages": "English, Hindi",
        "Subjects": "Anatomy, Physiology, Pharmacology",
        "Recommended_Skill": "Health Informatics",
        "Recommended_Project": [
            "Beginner: Designing a digital patient intake form prototype",
            "Intermediate: Patient Record Management Analytics Dashboard",
            "Advanced: Predictive model conceptualization for hospital bed availability"
        ],
        "Explanation": "Your strong foundation in clinical care makes you an excellent candidate for Health Informatics. Combining medical knowledge with data management is highly sought after in modern medical facilities."
    },
    {
        "Qualifications": "BPharm",
        "Skills": "Drug Dispensing, Pharmacology, Inventory Management",
        "Certifications": "Certified Pharmacy Technician",
        "Interests": "Medicine, Chemical Research",
        "Languages": "English, Spanish",
        "Subjects": "Biochemistry, Medicinal Chemistry",
        "Recommended_Skill": "Pharmacovigilance",
        "Recommended_Project": [
            "Beginner: Inventory tracker for local pharmacy stock",
            "Intermediate: Database system for tracking drug interactions",
            "Advanced: Adverse Drug Reaction Reporting System and Data Analysis"
        ],
        "Explanation": "Pharmacovigilance is a critical area ensuring drug safety. Your biochemical knowledge and interest in chemical research align perfectly with analyzing drug safety data."
    },
    # Finance
    {
        "Qualifications": "BBA / MBA Finance",
        "Skills": "Accounting, Financial Modeling, Excel",
        "Certifications": "CFA Level 1",
        "Interests": "Stock Market, Investments, Wealth Management",
        "Languages": "English",
        "Subjects": "Corporate Finance, Economics, Accounting",
        "Recommended_Skill": "Quantitative Finance & Algorithmic Trading",
        "Recommended_Project": [
            "Beginner: Stock portfolio tracker via API",
            "Intermediate: Backtesting a Moving Average Crossover Strategy",
            "Advanced: Automated Stock Trading Bot deployed on AWS"
        ],
        "Explanation": "Your financial modeling skills and interest in investments can be elevated by learning quantitative finance. Applying algorithms to trading is the future of wealth management."
    },
    {
        "Qualifications": "BCom",
        "Skills": "Bookkeeping, Tax Preparation",
        "Certifications": "Certified Public Accountant (CPA) Prep",
        "Interests": "Corporate Auditing, Taxation",
        "Languages": "English",
        "Subjects": "Tax Law, Auditing, Financial Accounting",
        "Recommended_Skill": "Forensic Accounting",
        "Recommended_Project": [
            "Beginner: Expense anomaly detector in Excel",
            "Intermediate: Rule-based flagging system for corporate expenses",
            "Advanced: Machine Learning fraud detection model for vast ledger data"
        ],
        "Explanation": "Your solid bookkeeping and auditing background makes Forensic Accounting an excellent niche. You can apply investigative skills to uncover financial discrepancies."
    },
    # Arts and Design
    {
        "Qualifications": "BA Fine Arts",
        "Skills": "Sketching, Painting, Digital Illustration",
        "Certifications": "Adobe Certified Professional (Photoshop)",
        "Interests": "Digital Media, Visual Storytelling",
        "Languages": "English, French",
        "Subjects": "Art History, Color Theory, Typography",
        "Recommended_Skill": "UI/UX Design",
        "Recommended_Project": [
            "Beginner: Redesigning a popular app's login screen",
            "Intermediate: Interactive prototype for a local business website",
            "Advanced: Full Mobile App Wireframing, Prototyping, and User Testing"
        ],
        "Explanation": "Your understanding of color theory and visual storytelling translates beautifully into UI/UX. Knowing how to engage users visually is the core of great product design."
    },
    {
        "Qualifications": "Bachelor of Design",
        "Skills": "Graphic Design, Branding, Layout",
        "Certifications": "Google UX Design",
        "Interests": "Web Design, Product Packaging",
        "Languages": "English",
        "Subjects": "Design Thinking, Ergonomics",
        "Recommended_Skill": "Motion Graphics and Animation",
        "Recommended_Project": [
            "Beginner: Animated lower-thirds and logo reveals",
            "Intermediate: Kinetic typography music lyric video",
            "Advanced: 2-minute Animated Product Explainer Video for a startup"
        ],
        "Explanation": "Adding motion graphics to your skillset will bring your static designs to life. It's highly requested in modern marketing and web branding."
    },
    # Engineering (Non-IT)
    {
        "Qualifications": "BTech Mechanical Engineering",
        "Skills": "AutoCAD, SolidWorks, Thermodynamics",
        "Certifications": "Certified SolidWorks Associate",
        "Interests": "Automotive Design, Robotics",
        "Languages": "English, German",
        "Subjects": "Mechanics, Fluid Dynamics, Materials Science",
        "Recommended_Skill": "Finite Element Analysis (FEA)",
        "Recommended_Project": [
            "Beginner: Static stress analysis on a simply supported beam",
            "Intermediate: Thermal analysis of an engine heat sink",
            "Advanced: Dynamic stress Simulation of a 3D-Printed Drone Frame"
        ],
        "Explanation": "Given your CAD skills and automotive interests, learning FEA will allow you to simulate and test your designs digitally, a crucial skill in modern engineering."
    },
    {
        "Qualifications": "BTech Civil Engineering",
        "Skills": "AutoCAD, Surveying, Structural Analysis",
        "Certifications": "LEED Green Associate",
        "Interests": "Sustainable Architecture, Urban Planning",
        "Languages": "English",
        "Subjects": "Structural Engineering, Concrete Technology",
        "Recommended_Skill": "Building Information Modeling (BIM)",
        "Recommended_Project": [
            "Beginner: 3D Revit model of a single-room shed",
            "Intermediate: Clash detection analysis on a multi-story building plan",
            "Advanced: Full 3D Modeling and Energy Analysis of an Eco-Friendly Smart Home"
        ],
        "Explanation": "BIM is revolutionizing civil engineering. Combining it with your interest in sustainability will make you highly competitive in modern green construction."
    },
    # Marketing
    {
        "Qualifications": "BBA Marketing",
        "Skills": "Social Media, Content Writing, SEO",
        "Certifications": "HubSpot Content Marketing",
        "Interests": "Brand Strategy, Consumer Behavior",
        "Languages": "English, Spanish",
        "Subjects": "Marketing Principles, Digital Marketing",
        "Recommended_Skill": "Performance Marketing & Data Analytics",
        "Recommended_Project": [
            "Beginner: Setting up Google Analytics 4 for a personal blog",
            "Intermediate: A/B testing Facebook Ads for a hypothetical product",
            "Advanced: End-to-end Ad Campaign with a live ROI data dashboard"
        ],
        "Explanation": "You already know how to write and manage content. Learning performance marketing will allow you to back your strategies with hard data and prove ROI."
    },
    # Education
    {
        "Qualifications": "BEd / BA English",
        "Skills": "Lesson Planning, Public Speaking, Writing",
        "Certifications": "TEFL / TESOL",
        "Interests": "E-Learning, Child Psychology, Literature",
        "Languages": "English, Spanish",
        "Subjects": "Pedagogy, Educational Psychology",
        "Recommended_Skill": "Instructional Design & E-Learning Development",
        "Recommended_Project": [
            "Beginner: Storyboarding a 5-minute microlearning module",
            "Intermediate: Creating an accessible PDF workbook with interactive quizzes",
            "Advanced: Fully Interactive Online Course using Articulate Storyline"
        ],
        "Explanation": "Your pedagogy knowledge is perfect for transitioning into Instructional Design, creating structured learning experiences for the rapidly growing EdTech sector."
    }
]

# Duplicate and tweak slightly to make the dataset a bit bigger
extended_data = []
for _ in range(3):  # Create a larger dataset for the model
    extended_data.extend(data)

df = pd.DataFrame(extended_data)

os.makedirs('data', exist_ok=True)
df.to_csv('data/skills_dataset.csv', index=False)
print("skills_dataset.csv generated successfully in 'data' folder.")
