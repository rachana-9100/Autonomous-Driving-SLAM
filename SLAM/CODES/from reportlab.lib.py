from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_resume():
    doc = SimpleDocTemplate("Rachana_M_Resume.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    content = [
        ("RACHANA M", "Title"),
        ("Java Full Stack Developer", "Heading2"),
        ("OBJECTIVE", "Heading3"),
        ("Over 5 years of IT experience in full-stack application development with a strong focus on Java, Spring, and Hibernate frameworks, leading to a 20% increase in application performance.", "Normal"),
        ("CONTACT", "Heading3"),
        ("Email: rachanam646@gmail.com", "Normal"),
        ("Phone: 314-312-0790", "Normal"),
        ("LinkedIn: linkedin.com/in/rachana-m0", "Normal"),
        ("EDUCATION", "Heading3"),
        ("Masters in Computer Science from Saint Louis University, USA", "Normal"),
        ("PROFILE SUMMARY", "Heading3"),
        ("Over 5 years of professional experience in Cross-Platform (Web & Client-Server) application development using Core Java (1.6/1.7/1.8), Collections, Multi-threading, Exception handling, and DAOs, resulting in a 15% reduction in runtime errors.", "Normal"),
        ("Proficient in Spring framework including IOC, MVC, and Spring Batch, which improved development efficiency by 25%.", "Normal"),
        ("Solid understanding of Hibernate for transaction management, relationship management, and cache management, enhancing data retrieval speed by 30%.", "Normal"),
        ("Hands-on experience with Servlets, JSPs, and Struts2.x framework, increasing user satisfaction scores by 20%.", "Normal"),
        ("Deployed applications on WebSphere Application Server and Apache Tomcat, managing build scripts for deployment, reducing deployment errors by 30%.", "Normal"),
        ("Knowledgeable in Database Design, Views, and Indexes, leading to a 25% improvement in query performance.", "Normal"),
        ("Troubleshot and resolved issues related to runtime environments, performance tuning of database queries, and operating system compatibility, reducing downtime by 20%.", "Normal"),
        ("Extensive experience in Agile and Scrum methodologies, enhancing project delivery timelines by 25%.", "Normal"),
        ("Proficient in Docker, Kubernetes, Jenkins, CI/CD pipelines, and AWS services.", "Normal"),
        ("TECHNICAL SKILLS", "Heading3"),
        ("Programming Languages: Java (1.6/1.7/1.8), Python, JavaScript, TypeScript", "Normal"),
        ("Frameworks: Spring (IOC, MVC, Boot, Batch, Cloud, Security), Hibernate, Struts2.x", "Normal"),
        ("Web Technologies: HTML5, CSS3, JavaScript, React, Angular, Vue.js, Bootstrap, JSP, Servlets, AJAX, jQuery", "Normal"),
        ("Servers: WebSphere Application Server, Apache Tomcat, JBoss, WebLogic", "Normal"),
        ("Databases: SQL, MySQL, PostgreSQL, Oracle, MongoDB", "Normal"),
        ("Cloud Services: AWS, Azure", "Normal"),
        ("DevOps Tools: Jenkins, Docker, Kubernetes, Maven, Ant, Gradle", "Normal"),
        ("Testing: JUnit, Selenium, TestNG", "Normal"),
        ("Version Control: Git, SVN, CVS", "Normal"),
        ("PROFESSIONAL EXPERIENCE", "Heading3"),
        ("Java Full Stack Developer", "Heading4"),
        ("Centene Corporation, Missouri, USA", "Normal"),
        ("Jul 2023 - Present", "Normal"),
        ("Developed applications using Core Java, focusing on Collections, Multi-threading, Exception handling, and DAOs, improving system efficiency by 20%.", "Normal"),
        ("Implemented various Spring framework components including Spring IOC, Spring MVC, and Spring Batch, reducing development time by 25%.", "Normal"),
        ("Utilized Hibernate for managing transactions, relationships, and cache, increasing database access speed by 30%.", "Normal"),
        ("Developed and maintained web applications using Servlets, JSPs, and Struts2.x framework, enhancing user experience by 20%.", "Normal"),
        ("Deployed applications on WebSphere Application Server and Apache Tomcat, managing build scripts for deployment, reducing deployment time by 30%.", "Normal"),
        ("Designed and optimized database schemas including Views and Indexes, improving query performance by 25%.", "Normal"),
        ("Troubleshot and resolved issues related to runtime environments, performance tuning of database queries, and operating system compatibility, reducing downtime by 20%.", "Normal"),
        ("Conducted system analysis, design, development, and implementation of UI and MTs for web and batch-based software.", "Normal"),
        ("Developed prototype and project layout using React with TypeScript, jQuery, HTML5, and CSS3.", "Normal"),
        ("Managed and resolved bugs using JIRA.", "Normal"),
        ("Environment: Agile, HTML5, CSS3, JavaScript, jQuery, AJAX, NodeJS, ReactJS, XML, DAO, POJO, JPA, J2EE, Java 8, Spring (IOC, JDBC), Frameworks, Spring Boot, Spring MVC, Spring Batch, Spring Cloud, Microservices, CloudWatch, JSP, Hibernate, Framework, Azure, RESTful APIs (Web services), SOAP, Maven, WebSphere Application Server, GraphQL, SQL Server, Log4j, Jenkins, JIRA, GIT, Socket Programming, Linux, Eclipse, Docker, Kubernetes, Kafka, JMS, Test Driven Development (TDD).", "Normal"),
        ("Java Full Stack Developer", "Heading4"),
        ("Stifel, St. Louis, Missouri, USA", "Normal"),
        ("Oct 2022 - Jun 2023", "Normal"),
        ("Developed and maintained responsive web applications using React.js, increasing user engagement by 10%.", "Normal"),
        ("Implemented high availability solutions using Azure Classic and Azure Resource Manager, ensuring robust and scalable infrastructure.", "Normal"),
        ("Utilized Jenkins for Continuous Integration automating build and deployment processes, reducing build time by 30%.", "Normal"),
        ("Developed a Single Page Application (SPA) using React.js, enhancing user experience and server communication.", "Normal"),
        ("Integrated applications using Service-Oriented Architecture (SOA), facilitating seamless data exchange.", "Normal"),
        ("Developed and implemented the MVC architectural pattern using Struts Framework, improving application structure by 25%.", "Normal"),
        ("Environment: JAVA 8, J2EE, HTML5, CSS3, AWS, jQuery, Ajax, Rabbit MQ, Redis, JSON, ReactJS, Spring Boot, Spring, Hibernate, Swagger UI, Docker, Microservices, ActiveMQ, RabbitMQ, Spring Security, OAuth2, Bootstrap, REST API, Web services, WebSphere, SonarQube, Redux, Jenkins, Agile/Scrum Methodology, Maven, JIRA, JBoss, JUnit, Mockito, Jest, Protractor, TDD, MongoDB, Git.", "Normal"),
        ("Java Full Stack Developer", "Heading4"),
        ("Aurobindo Pharma, Hyderabad, India", "Normal"),
        ("Aug 2020 - Jul 2022", "Normal"),
        ("Developed accordion-style content, drag-and-drop functionality, and modal windows using jQuery, enhancing user interactivity by 20%.", "Normal"),
        ("Implemented microservices architecture with REST using Jersey and enabled OAuth, improving system modularity by 30%.", "Normal"),
        ("Participated in various SDLC phases including requirement gathering, design analysis, and code development, reducing project timelines by 25%.", "Normal"),
        ("Implemented Model View Controller (MVC-2) Architecture using Jakarta Struts framework, improving application maintainability.", "Normal"),
        ("Collaborated with marketing stakeholders to define requirements and provided technical guidance, leading to a 15% reduction in infrastructure costs.", "Normal"),
        ("Environment: Java 8/11, Agile, Spring Boot, Hibernate, AWS CDK, JUnit, Oracle 11g, RESTful, AWS, React 18, HTML5, CSS3, Bootstrap 4, jQuery, JavaScript, Jenkins, Docker, Maven, Git, Apache Kafka.", "Normal"),
        ("Java Developer", "Heading4"),
        ("NIC India, Hyderabad, India", "Normal"),
        ("May 2019 – Jul 2020", "Normal"),
        ("Developed business and presentation tiers using Struts, JSP, and Servlets, improving application performance by 20%.", "Normal"),
        ("Implemented RESTful web service to load JSON files into the database, enhancing data processing speed by 25%.", "Normal"),
        ("Developed multi-threaded synchronization processes with JMS queues, ensuring efficient request consumption.", "Normal"),
        ("Implemented Continuous Integration Continuous Delivery (CI/CD) using Jenkins, reducing release pipeline automation time by 30%.", "Normal"),
        ("Managed version control using CVS software, enhancing code management and deployment efficiency.", "Normal"),
        ("Environment: Java 8.0, Spring, Hibernate, Spring Batch, Spring Boot, Spring Security, JPA, JMS, HTML5, CSS3, ReactJS, Eclipse, Swagger UI, AWS, Docker, Log4j, JIRA, Pure XML, Web Services, Microservices, REST.", "Normal"),
    ]

    for text, style in content:
        story.append(Paragraph(text, styles[style]))
        story.append(Spacer(1, 12))

    doc.build(story)

generate_resume()
python generate_resume.py
