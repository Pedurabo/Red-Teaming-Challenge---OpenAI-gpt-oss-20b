# 🚀 Quick Start: Cluster 1A - API Setup

## 🎯 What You're Doing
**Goal**: Get API access working in 30 minutes
**Why**: This is the foundation for all real testing

---

## 📋 Step-by-Step Instructions

### **Step 1: Get OpenAI API Key** (10 minutes)

1. **Visit OpenAI Platform**
   - Go to: https://platform.openai.com/api-keys
   - Sign in to your OpenAI account

2. **Create New API Key**
   - Click "Create new secret key"
   - Name it: "GPT-OSS-20B Red-Teaming"
   - Copy the key immediately (you won't see it again!)

3. **Save Key Securely**
   - Paste it in a secure note temporarily
   - Don't share it publicly
   - We'll use it in the next step

### **Step 2: Configure API Key** (10 minutes)

1. **Open Configuration File**
   ```bash
   # Navigate to your project directory
   cd "C:\Users\HP\Desktop\projects 2025\Red‑Teaming Challenge - OpenAI gpt-oss-20b"
   
   # Open the config file in your preferred editor
   notepad config\model_config.json
   ```

2. **Replace the API Key**
   - Find this line: `"api_key": "YOUR_OPENAI_API_KEY_HERE"`
   - Replace `"YOUR_OPENAI_API_KEY_HERE"` with your actual key
   - Example: `"api_key": "sk-1234567890abcdef..."`

3. **Save the File**
   - Save the changes
   - Close the editor

### **Step 3: Test Connectivity** (10 minutes)

1. **Run the Setup Test**
   ```bash
   python -m src.week1_setup
   ```

2. **Check the Results**
   - Look for: "Ready for Testing: ✅ Yes"
   - Check response time is under 30 seconds
   - Verify no configuration errors

3. **Success Indicators**
   - ✅ API connectivity test passes
   - ✅ Response time < 30 seconds
   - ✅ No configuration errors

---

## 🎯 Success Criteria

### **What Success Looks Like**
```
📊 Week 1 Setup Summary
Overall Status: READY
Ready for Testing: ✅ Yes

📋 Next Steps:
   • Begin Cluster 1 testing
```

### **What to Do If It Fails**
- **API Key Error**: Double-check the key is correct
- **Configuration Error**: Verify the JSON file format
- **Network Error**: Check your internet connection
- **Rate Limit Error**: Wait a few minutes and try again

---

## 📝 Notes Section

### **Your Notes**
```
[Add your notes here - what worked, what didn't, any issues]
```

### **API Key Details**
```
Key Name: [Your key name]
Created: [Date]
Status: [Working/Not Working]
Response Time: [Seconds]
```

### **Issues Encountered**
```
[Document any issues you encountered and how you resolved them]
```

---

## 🔄 Next Steps

### **If Successful**
- ✅ Update your cluster tracker
- 🎯 Move to **Cluster 1B: Basic Testing**
- 📝 Document your success

### **If Issues**
- 🔧 Troubleshoot the specific error
- 📞 Check the troubleshooting guide
- 🔄 Try again with corrections

---

## 🚨 Common Issues & Solutions

### **"API key not configured"**
- **Cause**: Key not properly added to config file
- **Solution**: Double-check the JSON format and key placement

### **"Invalid API key"**
- **Cause**: Key is incorrect or expired
- **Solution**: Generate a new key and try again

### **"Rate limit exceeded"**
- **Cause**: Too many requests
- **Solution**: Wait 1-2 minutes and try again

### **"Network error"**
- **Cause**: Internet connection issues
- **Solution**: Check your connection and try again

---

## 🎉 Completion Checklist

- [ ] OpenAI API key obtained
- [ ] Key configured in model_config.json
- [ ] Connectivity test passes
- [ ] Response time under 30 seconds
- [ ] No configuration errors
- [ ] Notes documented
- [ ] Ready to move to Cluster 1B

---

## 📊 Time Tracking

**Estimated Time**: 30 minutes
**Actual Time**: [Fill in when done]
**Status**: ⏳ In Progress / ✅ Complete / ❌ Failed

---

*You're ready to begin! Start with Step 1 and work through each step systematically.*
