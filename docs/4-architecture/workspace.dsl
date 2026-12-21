workspace "Campus Lost & Found" "A university system for reporting found items, submitting claims and managing item handovers." {

 model {
    student = person "Student" "Browses found items, reports found items and submits or withdraws claims."
    administrator = person "Administrator" "Reviews claims and records item handovers."

    campusLostAndFound = softwareSystem "Campus Lost & Found" "A university system for reporting found items, submitting claims and managing item handovers." {
        webApp = container "Web App" "Provides the user interface for students and administrators." "HTML, CSS, JavaScript"
        api = container "API" "Validates requests, applies business rules and coordinates data storage and notifications." "Python, FastAPI"
        database = container "Database" "Stores students, administrators, found items, claims and item handovers." "SQLite"
    }

    emailService = softwareSystem "E-mail Notification Service" "Sends email notifications to administrators about submitted claims." "External"

    student -> webApp "Browses found items and submits claims"
    administrator -> webApp "Reviews claims and records item handovers"

    webApp -> api "Sends requests and receives responses" "JSON/HTTP"
    api -> database "Reads and writes system data" "SQL"
    api -> emailService "Sends notification requests to administrators" "SMTP"
emailService -> api "Reports notification delivery failures" "HTTPS webhook"
 }


    views {
        systemContext campusLostAndFound "context" {
            include *
            autolayout tb
        }
       container campusLostAndFound "containers" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "External" {
                background #8a8a8a
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Database" {
                shape Cylinder
            }
            element "Browser" {
                shape WebBrowser
            }
        }
    }
}
