-- אחרי שיוצרים משתמש ב-Authentication > Users, מריצים פעם אחת לכל אחד.
-- owner = גיא, manager = דנה, sales = איש מכירות (רואה פניות בלבד)
insert into app.members(user_id, role, name)
select id, 'owner', 'גיא' from auth.users where email = 'GUY_EMAIL'
on conflict (user_id) do update set role = excluded.role, name = excluded.name;
