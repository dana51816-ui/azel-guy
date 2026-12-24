# אצל גיא

שתי כניסות באותה כתובת:
- `/` ניהול - גיא, דנה, ובהמשך איש מכירות. אימייל וסיסמה.
- `/m/` מאמנים - טלפון וסיסמה אישית בת 6 ספרות.

## הפעלה בפעם הראשונה (כ-20 דקות)

**1. מסד הנתונים**
1. נכנסים ל-supabase.com, פותחים פרויקט חדש. אזור: אירופה (Frankfurt). את סיסמת המסד שומרים במקום בטוח.
2. SQL Editor > New query, מדביקים את כל `supabase/migrations/0001_init.sql`, Run.
3. Authentication > Sign In / Providers: מכבים את "Allow new users to sign up".
4. Authentication > Users > Add user: יוצרים את גיא ואת דנה, כל אחד עם האימייל שלו.
5. SQL Editor: מריצים את `supabase/add_member.sql` עם האימייל של גיא (`owner`), ושוב לדנה (`manager`, ושם דנה).

**2. חיבור**
בקובץ `web/config.js` ממלאים את Project URL ואת המפתח הציבורי (anon או publishable), מתוך Project Settings > API. לא את `service_role`.

**3. העלאה**
ב-Netlify: Add new site > Deploy manually, גוררים את התיקייה `web`. מקבלים כתובת.
חוזרים ל-Supabase, Authentication > URL Configuration, ומדביקים את הכתובת ב-Site URL וב-Redirect URLs.

**4. מאמן ראשון**
ניהול > מאמנים > מאמן חדש, עם טלפון. שומרים, פותחים אותו שוב > "יצירת סיסמה אישית" > "שליחה".

## ב-Claude Code
פותחים את התיקייה וכותבים:
> קרא את CLAUDE.md ואת docs/SPEC.md. עזור לי להעלות את המערכת לאוויר לפי README, צעד אחד בכל פעם, ובסוף ודא שמאמן בדיקה מצליח לדווח ורואה רק את המתאמנים שלו.

## בדיקות
`PGHOST=... PGPORT=... tests/run.sh`
