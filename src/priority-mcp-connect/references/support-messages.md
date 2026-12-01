# Priority support message templates

Fill in everything the user already told you before showing the message. Never leave brackets empty. If unsure of something, write "as far as we know: X — please confirm" rather than leaving it blank. Offer the version matching the user's language.

## 1. Prerequisites check (use after Phase 1 when anything is "No" or "Not sure")

### Hebrew
```
שלום,
אנו מעוניינים לחבר את Priority ל-Claude באמצעות שרת ה-MCP הרשמי של Priority.
מספר לקוח: [___] | סביבה: [ענן / לא בטוחים] | כתובת הכניסה: [___]

נבקש לבדוק ולאשר:
1. האם הסביבה שלנו בענן Priority, ובאיזו גרסה (נדרשת 26.0 ומעלה)?
2. האם המהדורה שלנו ([Pro / Zoom]) תומכת במודול API ובשרת ה-MCP?
3. האם יש לנו מודול API ורישיון API פנוי? אם לא — מה נדרש לרכישת רישיון נוסף?
4. כמה טרנזקציות API כלולות ברישיון שלנו (דוח "הצגת רישיון מותקן")?
5. [אם אין הרשאות אדמין:] נבקש לפתוח משתמש ייעודי בשם Claude_Priority בהרשאות צפייה בלבד, ללא גישה לשכר, משאבי אנוש ומנהל המערכת, ולשייך לו רישיון API.

תודה!
```

### English
```
Hello,
We'd like to connect Priority to Claude using Priority's official MCP server.
Customer number: [___] | Environment: [Cloud / not sure] | Login URL: [___]

Please confirm:
1. Are we on Priority Cloud, and which version (26.0+ is required)?
2. Does our edition ([Pro / Zoom]) include the API module and MCP server access?
3. Do we have the API module and an unassigned API license? If not, what's needed to add one?
4. How many API transactions does our license include ("Show installed license" report)?
5. [If no admin rights:] Please create a dedicated user "Claude_Priority" with read-only privileges, no access to payroll, HR or System Management, and assign it an API license.

Thank you!
```

## 2. MCP not enabled (URL returns 404 / not found)

### Hebrew
```
שלום,
אנו מנסים להתחבר לשרת ה-MCP בכתובת [URL] (סביבה [TENANT]) ומקבלים שגיאה עוד לפני מסך ההזדהות. האם תמיכת ה-MCP פעילה לסביבה שלנו? אם לא — נבקש להפעילה ולעדכן.
תודה!
```

### English
```
Hello,
We're trying to connect to the MCP server at [URL] (tenant [TENANT]) and get an error before any login screen. Is MCP enabled for our environment? If not, please enable it and let us know.
Thank you!
```

## 3. Assign API license to the dedicated user

### Hebrew
```
שלום, נבקש לשייך את רישיון ה-API [הנוסף שרכשנו] למשתמש [Claude_Priority]. תודה!
```

### English
```
Hello, please assign our [additional] API license to the user [Claude_Priority]. Thank you!
```
