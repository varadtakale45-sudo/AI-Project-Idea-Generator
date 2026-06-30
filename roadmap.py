def get_roadmap(language, interest):

    roadmaps = {

        ("Python", "AI"): [
            "Python Basics",
            "NumPy",
            "Pandas",
            "OpenCV",
            "TensorFlow",
            "Build AI Project"
        ],

        ("Java", "AI"): [
            "Java Basics",
            "OOP",
            "Collections",
            "Spring Boot",
            "DL4J",
            "Build AI Project"
        ],

        ("C++", "AI"): [
            "C++ Basics",
            "STL",
            "OOP",
            "OpenCV",
            "ONNX Runtime",
            "Build AI Project"
        ],

        ("C#", "AI"): [
            "C# Basics",
            ".NET",
            "ML.NET",
            "OpenCVSharp",
            "Build AI Project"
        ],

        ("Python", "Web Development"): [
            "Python",
            "Flask",
            "HTML",
            "CSS",
            "JavaScript",
            "Deploy"
        ],

        ("Java", "Web Development"): [
            "Java",
            "Spring Boot",
            "HTML",
            "CSS",
            "JavaScript",
            "Deploy"
        ],

        ("C#", "Web Development"): [
            "C#",
            "ASP.NET Core",
            "HTML",
            "CSS",
            "JavaScript",
            "Deploy"
        ],

        ("C++", "Web Development"): [
            "C++",
            "Crow Framework",
            "HTML",
            "CSS",
            "JavaScript",
            "Deploy"
        ],

        ("HTML/CSS/JavaScript", "Web Development"): [
        "HTML Basics",
        "CSS Basics",
        "Flexbox & Grid",
        "Responsive Design",
        "JavaScript Basics",
        "DOM Manipulation",
        "ES6+",
        "REST APIs",
        "Git & GitHub",
        "Deploy Website"
    ]
    }

    return roadmaps.get(
        (language, interest),
        ["Learn Basics", "Build Project"]
    )