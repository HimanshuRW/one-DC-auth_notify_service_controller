### send sms login otp 
- it simply load the sms-template with name = LOGINOTP
```
request = {
    event:'send_login_otp',
    data : {
        phone : "1234567890",
        email : "himanshurw56@gmail.com", 
        otp : "123456"
    }
}
```
- we need one of them : phone or email

### send general notification 
```
request = {
    event : "send_by_params",
    data : {
        params : {
          serviceId: "AUTH",
          subgroupId: "SG-636656",
        },
        body : {
           placeholder: { "@@OTP": "565656", key2: "value2" },
           email: "user@example.com",
           phone: "1234567890",
           device_id: [{ device_id: "device123", user_type:"admin" }],
           subject: "Test Subject",
           data: { customKey: "customValue" },
           attachment_url: "https://example.com/attachment.pdf",
         }
    }
}
```

### slackAlert 
```
request = {
    event : "slackAlert",
    data : {
        title : "ABC",
        message : "XYZ",
        action : "OPTIONAL"
    }
}
```

### postCrashMessage
```
request = {
    event : "postCrashMessage",
    data : {
        NODE_ENV : "DEV",
        jiraInfo : {
            jiraUrl : "--", 
            jiraTicketId : "ACT-95"
        },
        service : {
            service_id : "--",
            service_title : "--",
            total_number_of_instances : 2
        }
    }
}
```
### postRecoveryMessage
```
request = {
    event : "postRecoveryMessage",
    data : {
        NODE_ENV : "DEV",
        service : {
            service_id : "--",
            service_title : "--",
            total_number_of_instances : 2
        }
    }
}
```