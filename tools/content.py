# All text on the site lives here. Each pair is (English, Bangla).
# After an edit, run:  python3 tools/build.py

SITE = 'https://kawsermahmudemon.vercel.app'
EMAIL = 'emonsarker.personal@gmail.com'
PHONE = '+880 1575730125'
LINKEDIN = 'https://www.linkedin.com/in/kawsermahmudemon/'
FACEBOOK = 'https://www.facebook.com/kawsermahmudemon'
INSTAGRAM = 'https://www.instagram.com/kawsermahmudemon'
LEETCODE = 'https://leetcode.com/u/kawsermahmudemon/'
GITHUB = 'https://github.com/kawsermahmudemon'

T = dict(
    skip=('Skip to content', 'মূল লেখায় যান'),
    nav_work=('Work', 'কাজ'), nav_about=('About', 'পরিচয়'), nav_journey=('Journey', 'পথচলা'),
    nav_cert=('Certificates', 'সার্টিফিকেট'), nav_contact=('Contact', 'যোগাযোগ'),
    find=('Search', 'খুঁজুন'),
    h1a=('I come from a weaving town.', 'আমার বাড়ি তাঁতের শহরে।'), h1b=('I write software.', 'আমি সফটওয়্যার লিখি।'),
    lead=("I'm Emon Sarker, a Computer Science and Engineering student at Southeast University. I build AI tools, web apps and small machines, mostly for problems I grew up around in Belkuchi, Bangladesh.",
          'আমি ইমন সরকার, সাউথইস্ট ইউনিভার্সিটিতে কম্পিউটার সায়েন্স অ্যান্ড ইঞ্জিনিয়ারিং পড়ি। AI টুল, ওয়েব অ্যাপ আর ছোট যন্ত্র বানাই। বেশিরভাগই বেলকুচিতে বড় হতে হতে দেখা সমস্যার জন্য।'),
    see_work=('See my work', 'আমার কাজ দেখুন'), get_cv=('Download CV', 'সিভি ডাউনলোড'),
    weave_label=('Weave your own name', 'নিজের নাম বুনুন'), weave_btn=('Weave', 'বুনুন'), weave_save=('Save cloth', 'কাপড় সেভ করুন'),
    weave_note=('Looms ran on punched cards long before computers did. This one runs in your browser.',
                'কম্পিউটারের বহু আগে তাঁত চলত পাঞ্চ কার্ডে। এই তাঁতটা চলছে আপনার ব্রাউজারে।'),
    work_h=('Work', 'কাজ'),
    work_p=('Start with the ones you can use right now. Six open in your browser, and you can look around without an account.',
            'যেগুলো এখনই চালিয়ে দেখা যায়, সেগুলো আগে। ছয়টা ব্রাউজারেই খোলে। ঘুরে দেখতে অ্যাকাউন্ট লাগবে না।'),
    more_h=('Machines, groups and earlier work', 'যন্ত্র, সংগঠন আর আগের কাজ'),
    more_p=('Every one has its own cloth. Open it to read more.', 'প্রতিটার নিজের কাপড় আছে। খুললে বিস্তারিত পাবেন।'),
    open_live=('Open the app', 'অ্যাপটা খুলুন'), open_repo=('See it in motion', 'চলতে দেখুন'), open_site=('Open the site', 'সাইটটা খুলুন'), see_code=('See the code', 'কোড দেখুন'),
    f_all=('All', 'সব'), f_software=('Software', 'সফটওয়্যার'), f_hardware=('Hardware', 'যন্ত্র'), f_community=('Community', 'সমাজ'), f_business=('Business', 'ব্যবসা'),
    about_h=('The river took our house in 2014', '২০১৪ সালে নদী আমাদের বাড়ি নিয়ে গেল'),
    about_1=('I grew up in Belkuchi, Sirajganj, where load-shedding and monsoon floods were ordinary. The year the Jamuna took our home, I saw how little protects a village when things go wrong.',
             'আমি বড় হয়েছি সিরাজগঞ্জের বেলকুচিতে। লোডশেডিং আর বর্ষার বন্যা সেখানে রোজকার ব্যাপার। যে বছর যমুনা আমাদের বাড়ি নিল, সেবার দেখলাম বিপদে একটা গ্রামকে বাঁচানোর মতো কত কম কিছু থাকে।'),
    about_q=("Don't wait for the world to give you a chance. Create one.", 'সুযোগ কেউ দেবে বলে বসে থেকো না। নিজেই তৈরি করো।'),
    about_qb=('My mother', 'আমার মা'),
    about_2=('So I started with what was around: cheap sensors, slow internet, a school science fair. Since then I have built a food-serving robot, a blood donor database and an online market for local weavers.',
             'হাতের কাছে যা ছিল তা দিয়েই শুরু করি: সস্তা সেন্সর, ধীর ইন্টারনেট, স্কুলের বিজ্ঞান মেলা। এরপর বানিয়েছি খাবার পরিবেশনের রোবট, রক্তদাতার ডেটাবেস আর স্থানীয় তাঁতিদের অনলাইন বাজার।'),
    about_3=('Now I study in Dhaka and spend most of my time on Java, Python and applied AI. I like work where someone can use the result the same week.',
             'এখন ঢাকায় পড়ি, বেশিরভাগ সময় যায় Java, Python আর AI নিয়ে। এমন কাজ ভালো লাগে, যার ফল কেউ সেই সপ্তাহেই ব্যবহার করতে পারে।'),
    tools_h=('What I work with', 'যা নিয়ে কাজ করি'),
    journey_h=('Journey', 'পথচলা'),
    rec_h=('Recognition', 'স্বীকৃতি'), quotes_h=('What my teachers say', 'শিক্ষকদের কথা'),
    quotes_p=('From their recommendation letters, September 2025.', 'তাঁদের সুপারিশপত্র থেকে, সেপ্টেম্বর ২০২৫।'),
    cert_h=('Certificates', 'সার্টিফিকেট'),
    code_h=('Code on GitHub', 'GitHub-এ আমার কোড'),
    code_p=('Public repositories you can read, run and change.', 'সবার জন্য খোলা কোড, পড়তে, চালাতে আর বদলাতে পারেন।'),
    code_all=('Open my GitHub profile', 'আমার GitHub প্রোফাইল খুলুন'),
    write_h=('Writing', 'লেখালেখি'),
    contact_h=("Have a problem worth solving? Write to me.", 'সমাধান করার মতো সমস্যা আছে? আমাকে লিখুন।'),
    contact_p=("I'm open to work, internships and good collaborations.", 'কাজ, ইন্টার্নশিপ বা একসঙ্গে কিছু করার জন্য আমি প্রস্তুত।'),
    form_name=('Your name', 'আপনার নাম'), form_msg=('What do you want to make or fix?', 'কী বানাতে বা ঠিক করতে চান?'),
    form_send=('Continue in email', 'ইমেইলে পাঠান'), form_copy=('Copy my address', 'ঠিকানা কপি করুন'),
    form_hint=('This opens your email app with the message ready. Nothing is stored here.', 'আপনার ইমেইল অ্যাপে মেসেজটা তৈরি অবস্থায় খুলবে। এখানে কিছু জমা থাকে না।'),
    c_email=('Email', 'ইমেইল'), c_phone=('Phone', 'ফোন'), c_place=('Home', 'বাড়ি'), c_time=('My time now', 'আমার এখানে এখন'),
    place=('Belkuchi, Sirajganj, Bangladesh', 'বেলকুচি, সিরাজগঞ্জ, বাংলাদেশ'),
    skip_photos=('Away from the screen', 'পর্দার বাইরে'),
    river_cap=('The Padma at Mawa, August 2026. Power lines cross the water to the far bank.', 'মাওয়ার পদ্মা, আগস্ট ২০২৬। নদী পেরিয়ে ওপারে গেছে বিদ্যুতের লাইন।'),
    chip_cap=('A processor from my own desktop computer.', 'আমার নিজের ডেস্কটপের প্রসেসর।'),
    pond_cap=('Kamarkhanda, Sirajganj', 'কামারখন্দ, সিরাজগঞ্জ'),
    more_cert=('Show all 25 certificates', '২৫টা সার্টিফিকেটই দেখুন'),
    cert_p=('Courses, workshops and competitions since 2023. Open one to see it in full.', '২০২৩ থেকে করা কোর্স, কর্মশালা আর প্রতিযোগিতা। খুললে পুরোটা দেখা যাবে।'),
    k_all=('All', 'সব'), k_tech=('AI and technology', 'AI ও প্রযুক্তি'), k_leadership=('Leadership', 'নেতৃত্ব'), k_design=('Design and media', 'ডিজাইন ও মিডিয়া'), k_volunteer=('Volunteering', 'স্বেচ্ছাসেবা'), k_language=('Language and study', 'ভাষা ও পড়াশোনা'),
    foot=('Designed around the handlooms of Belkuchi.', 'নকশার অনুপ্রেরণা বেলকুচির তাঁত।'),
)

# Projects people can use. id, (ground, thread), title, short, highlights, tags, live address, code, picture in both languages?, picture description
LIVE = [
    ('teronodi', ('leaf', 'cotton'), ('Teronodi', 'তেরোনদী'),
     ('The website and office system of an agency for study, work, Hajj and travel abroad.', 'বিদেশে পড়া, কাজ, হজ আর ভ্রমণের এজেন্সির ওয়েবসাইট ও পুরো অফিস।'),
     [('Opens on a satellite map, where a plane flies from Dhaka to the country you choose', 'শুরুতেই স্যাটেলাইট মানচিত্র, যে দেশ বাছবেন প্লেন ঢাকা থেকে সেখানে উড়ে যায়'),
      ('Rules, costs and papers for 47 countries, with free mock tests and a visa photo maker', '৪৭টা দেশের নিয়ম, খরচ আর কাগজের তালিকা, সাথে ফ্রি মক টেস্ট আর ভিসার ছবি বানানোর যন্ত্র'),
      ('Clients follow their file, papers and receipts on their own page, and the office runs everything from its desk', 'গ্রাহক নিজের পাতায় ফাইল, কাগজ আর রসিদ দেখেন, অফিস এক জায়গা থেকে সব চালায়'),
      ('Flight and hotel booking, invoices with a code anyone can check, in Bangla and English', 'বিমান আর হোটেল বুকিং, যাচাই করা যায় এমন ইনভয়েস, বাংলা আর ইংরেজিতে')],
     'TypeScript, React, Hono, PostgreSQL', 'https://teronodi.vercel.app', '', True,
     'A satellite map at night with a flight from Dhaka to Tokyo and a card about Japan'),
    ('ai-projects', ('indigo', 'turmeric'), ('AI Projects', 'AI প্রজেক্ট'),
     ('Seven AI projects behind one web app. Draw a digit and a network I trained reads it.', 'এক ওয়েব অ্যাপে সাতটা AI প্রজেক্ট। একটা সংখ্যা আঁকুন, আমার ট্রেন করা নেটওয়ার্ক পড়ে দেবে।'),
     [('Reads handwriting: 99.64% right on 10,000 test digits it had never seen', 'হাতের লেখা পড়ে: আগে না দেখা ১০,০০০ সংখ্যার ৯৯.৬৪% ঠিক'),
      ('Finds objects, faces and body poses through your camera', 'ক্যামেরায় জিনিস, মুখ আর শরীরের ভঙ্গি চেনে'),
      ('Answers from your own documents in Bangla or English, and shows the source', 'আপনার ডকুমেন্ট থেকে বাংলা বা ইংরেজিতে উত্তর দেয়, উৎসসহ')],
     'Python, PyTorch, ONNX, FastAPI', 'https://emon-ai-projects.vercel.app', 'https://github.com/kawsermahmudemon/ai-projects', False,
     'A handwritten 3 on a drawing pad, recognised as 3 with 96% certainty'),
    ('ekhari', ('alta', 'cotton'), ('Ek Hari', 'এক হাঁড়ি'),
     ('Meals, bazar and month-end accounts for people who share a mess.', 'মেসের মিল, বাজার আর মাস শেষের হিসাব।'),
     [('Everyone has a plate. Tap it to eat or skip, and the cook sees the count', 'সবার একটা করে থালা। চাপ দিলেই খাবে বা খাবে না, রাঁধুনি সংখ্যা দেখেন'),
      ('The meal rate and each balance are always right, to the last poisha', 'মিল রেট আর কার কত বাকি, শেষ পয়সা পর্যন্ত মেলে'),
      ('A closed month stays closed. What is owed moves to the next one', 'বন্ধ করা মাস আর বদলায় না। বাকি টাকা পরের মাসে যায়')],
     'TypeScript, React, Hono, PostgreSQL', 'https://ekhari.vercel.app', 'https://github.com/kawsermahmudemon/ekhari', True,
     'Six steel plates on a red floor. A full plate means that person eats tonight'),
    ('shara', ('indigo', 'cotton'), ('Shara', 'সাড়া'),
     ('Reads emergency messages and tells a volunteer team who to reach first.', 'জরুরি বার্তা পড়ে স্বেচ্ছাসেবক দলকে বলে কার কাছে আগে যেতে হবে।'),
     [('Understands Bangla, Banglish and English', 'বাংলা, বাংলিশ আর ইংরেজি বোঝে'),
      ('Shows urgency the way the coast does, with one to three red flags', 'উপকূলের সংকেতের মতো এক থেকে তিনটা লাল পতাকায় জরুরি বোঝায়'),
      ('Says why it chose that, and a person can change it with one tap', 'কেন এমন বলল সেটাও লেখে, মানুষ এক চাপে বদলাতে পারে')],
     'TypeScript, React, Hono, PostgreSQL', 'https://shara-teal.vercel.app', 'https://github.com/kawsermahmudemon/shara', True,
     'A list of messages sorted by urgency, with a fire in Sylhet opened beside it'),
    ('biyebari', ('turmeric', 'alta'), ('Biyebari', 'বিয়েবাড়ি'),
     ('Guests, invitations, meal batches and money for a wedding.', 'বিয়ের অতিথি, দাওয়াত, খাবারের ব্যাচ আর টাকার হিসাব।'),
     [('Each family is a marigold that opens when they say they are coming', 'প্রতিটা পরিবার একটা গাঁদা, আসছে জানালে ফুল ফোটে'),
      ('Invitations go out on WhatsApp, and guests answer without an account', 'দাওয়াত যায় WhatsApp-এ, অতিথির কোনো অ্যাকাউন্ট লাগে না'),
      ('Seats everyone in batches and keeps families together', 'সবাইকে ব্যাচে বসায়, পরিবার একসঙ্গে রাখে')],
     'TypeScript, React, Hono, PostgreSQL', 'https://biyebari-sigma.vercel.app', 'https://github.com/kawsermahmudemon/biyebari', True,
     'A garland of marigolds across a yellow page: 58 people are coming and 66 have not answered'),
    ('kham', ('cotton', 'indigo'), ('Kham', 'খাম'),
     ('Going abroad to study or to work, with every paper in its envelope.', 'বিদেশে পড়তে বা কাজে যাওয়ার প্রস্তুতি, সব কাগজ এক খামে।'),
     [('Every application is an envelope, and every finished paper is a stamp', 'প্রতিটা আবেদন একটা খাম, তৈরি হওয়া প্রতিটা কাগজ একটা ডাকটিকিট'),
      ('17 scholarships and 21 ways to work in 17 countries, each with its cost, rules and official source', '১৭টা বৃত্তি আর ১৭ দেশে কাজে যাওয়ার ২১টা পথ, প্রতিটার খরচ, শর্ত আর উৎসসহ'),
      ('Vacancies from government notices, a fraud check, and an office to keep them up to date', 'সরকারি বিজ্ঞপ্তি থেকে চাকরি, দালাল যাচাই, আর হালনাগাদ রাখার জন্য অফিস')],
     'TypeScript, React, Hono, PostgreSQL', 'https://kham-five.vercel.app', 'https://github.com/kawsermahmudemon/kham', True,
     'Two brown envelopes with coloured stamps, one going to a university and one to a factory'),
    ('garibhara', ('leaf', 'turmeric'), ('GariBhara', 'গাড়ি ভাড়া'),
     ('A desktop program for a small car rental shop, in plain Java with no library.', 'ছোট গাড়ি ভাড়ার দোকানের ডেস্কটপ প্রোগ্রাম। শুধু Java, কোনো লাইব্রেরি ছাড়া।'),
     [('Cars drive out of the yard when they are rented and back when they return', 'ভাড়া দিলে গাড়ি উঠান থেকে বেরিয়ে যায়, ফেরত এলে ঢোকে'),
      ('Drag across the calendar to book. Clashes show while you choose', 'ক্যালেন্ডারে টেনে বুকিং, তারিখ মিলে গেলে সঙ্গে সঙ্গে দেখায়'),
      ('Discounts, late fees and receipts follow the rules of the shop', 'ছাড়, দেরির জরিমানা আর রসিদ চলে দোকানের নিয়মে')],
     'Java, Swing, Java2D', '', 'https://github.com/kawsermahmudemon/garibhara', False,
     'A yard with eight drawn cars, tasks for today and a chart of money received'),
]

# id, category, motif, (ground, thread), title, short, details, tags, link
WORK = [
    ('car-rental', 'software', 'car', ('alta', 'cotton'), ('Car Rental Management System', 'কার রেন্টাল ম্যানেজমেন্ট সিস্টেম'),
     ('A desktop app for a car rental shop. In progress with a team of five.', 'গাড়ি ভাড়ার দোকানের ডেস্কটপ অ্যাপ। পাঁচজনের দলে কাজ চলছে।'),
     ('A university project in Java. It will handle cars, customers, rentals, bills and reports, with data kept in files. I am working on the car module: the vehicle classes and how each type of car works out its rent.',
      'Java দিয়ে বিশ্ববিদ্যালয়ের প্রজেক্ট। গাড়ি, কাস্টমার, ভাড়া, বিল আর রিপোর্ট সামলাবে, ডেটা থাকবে ফাইলে। আমি করছি গাড়ির মডিউল: গাড়ির ক্লাস আর কোন গাড়ির ভাড়া কীভাবে হিসাব হবে।'),
     'Java, Swing, Git', 'https://github.com/bijoymitrastartup/Car-Rental-Management-System'),
    ('blood-club', 'software', 'drop', ('cotton', 'alta'), ('Shohagpur Blood Donation Club', 'সোহাগপুর ব্লাড ডোনেশন ক্লাব'),
     ('A donor database that connects rural patients with blood donors.', 'গ্রামের রোগীর সঙ্গে রক্তদাতাকে মিলিয়ে দেওয়ার ডেটাবেস।'),
     ('I founded the club and built its web and mobile database so that families could find a matching donor quickly during shortages.',
      'ক্লাবটা আমি শুরু করি, আর ওয়েব ও মোবাইলের ডেটাবেসটা বানাই, যাতে রক্তের সংকটে পরিবারগুলো দ্রুত মিল থাকা দাতা পায়।'),
     'App development, Database', ''),
    ('smart-farm', 'hardware', 'leaf', ('leaf', 'turmeric'), ('Smart Agriculture', 'স্মার্ট কৃষি'),
     ('A soil moisture monitor made with Arduino and custom sensors.', 'Arduino আর নিজের বানানো সেন্সরে মাটির আর্দ্রতা মাপার যন্ত্র।'),
     ('The prototype showed an 18% increase in crop yield and won second place at the Regional Science Olympiad.',
      'প্রোটোটাইপে ফলন ১৮% বেড়েছিল, আর এটা আঞ্চলিক বিজ্ঞান অলিম্পিয়াডে দ্বিতীয় হয়।'),
     'Arduino, IoT, Sensors', ''),
    ('robot', 'hardware', 'robot', ('turmeric', 'indigo'), ('Food-serving Robot', 'খাবার পরিবেশনের রোবট'),
     ('Designed, wired and programmed from scratch for a school science fair.', 'স্কুলের বিজ্ঞান মেলার জন্য শুরু থেকে নিজে নকশা, তার জোড়া আর প্রোগ্রাম করা।'),
     ('I designed the circuit, assembled the body and wrote the motor control logic myself.',
      'সার্কিটের নকশা, শরীর জোড়া লাগানো আর মোটর চালানোর লজিক, সবই নিজে করেছি।'),
     'Robotics, Circuit design, Motor control', ''),
    ('digital-market', 'business', 'shuttle', ('indigo', 'alta'), ('Belkuchi Digital Market', 'বেলকুচি ডিজিটাল মার্কেট'),
     ('An online market that lets handloom weavers sell to buyers across the country.', 'অনলাইন বাজার, যেখানে তাঁতিরা সরাসরি সারা দেশে কাপড় বেচতে পারেন।'),
     ('It connects more than 200 rural weavers directly with national buyers. Their income rose by about 20%.',
      'দুইশর বেশি তাঁতিকে সরাসরি দেশের ক্রেতাদের সঙ্গে যুক্ত করেছে। তাঁদের আয় প্রায় ২০% বেড়েছে।'),
     'E-commerce, Web, Logistics', ''),
    ('rural-health', 'community', 'heart', ('cotton', 'leaf'), ('Rural Health and Tech', 'গ্রামীণ স্বাস্থ্য ও প্রযুক্তি'),
     ('Twelve village health camps and a maternal health app prototype.', 'বারোটা গ্রামে স্বাস্থ্য ক্যাম্প আর মায়েদের স্বাস্থ্য অ্যাপের প্রোটোটাইপ।'),
     ('As project lead I organised the camps, which reached more than 3,500 villagers, and prototyped an app that supported over 200 women.',
      'প্রজেক্ট লিড হিসেবে ক্যাম্পগুলো আয়োজন করি, সাড়ে তিন হাজারের বেশি গ্রামবাসী সেবা পান। সঙ্গে একটা অ্যাপের প্রোটোটাইপ বানাই, যা দুইশর বেশি নারীর কাজে লাগে।'),
     'Mobile app, Health, Prototyping', ''),
    ('ncrl', 'community', 'code', ('alta', 'turmeric'), ('National Coding and Robotics League', 'ন্যাশনাল কোডিং অ্যান্ড রোবোটিক্স লিগ'),
     ('Hackathons for students who live far from the tech hubs.', 'প্রযুক্তির বড় শহর থেকে দূরের শিক্ষার্থীদের জন্য হ্যাকাথন।'),
     ('I founded the league in 2019. It has run six regional hackathons for more than 600 students, and a programme called Girls in Code.',
      '২০১৯ সালে লিগটা শুরু করি। ছয়টা আঞ্চলিক হ্যাকাথনে ছয়শর বেশি শিক্ষার্থী অংশ নিয়েছে, সঙ্গে আছে "গার্লস ইন কোড" কর্মসূচি।'),
     'Education, Leadership', ''),
    ('ecojute', 'business', 'bag', ('turmeric', 'leaf'), ('EcoJute Tech Bags', 'ইকোজুট টেক ব্যাগ'),
     ('Jute bags with QR tracking, sold in place of plastic.', 'প্লাস্টিকের বদলে QR ট্র্যাকিংসহ পাটের ব্যাগ।'),
     ('A small company I founded. It employed 10 women, sold more than 5,000 bags and replaced about 8,000 kg of plastic.',
      'আমার শুরু করা ছোট একটা ব্যবসা। ১০ জন নারী কাজ করেছেন, পাঁচ হাজারের বেশি ব্যাগ বিক্রি হয়েছে, আর প্রায় ৮,০০০ কেজি প্লাস্টিক কম লেগেছে।'),
     'Startup, QR tracking', ''),
    ('literacy', 'community', 'book', ('leaf', 'cotton'), ('Weekend Literacy Camp', 'উইকেন্ড লিটারেসি ক্যাম্প'),
     ('English and computer lessons for street children, every Saturday.', 'প্রতি শনিবার পথশিশুদের ইংরেজি আর কম্পিউটার শেখানো।'),
     ('I taught 45 children for three years, then trained seven junior volunteers to carry it on.',
      'তিন বছর ৪৫ জন শিশুকে পড়িয়েছি, তারপর সাতজন ছোট স্বেচ্ছাসেবককে তৈরি করেছি কাজটা চালিয়ে নিতে।'),
     'Teaching, Volunteering', ''),
    ('green', 'community', 'tree', ('indigo', 'leaf2'), ('Project Green Bangladesh', 'প্রজেক্ট গ্রিন বাংলাদেশ'),
     ('A school network that plants trees against soil erosion.', 'মাটির ক্ষয় ঠেকাতে গাছ লাগানোর স্কুল-নেটওয়ার্ক।'),
     ('I founded the club and led it across 17 schools. Together we planted more than 1,700 trees and involved over 2,500 students.',
      'ক্লাবটা শুরু করে ১৭টা স্কুলে ছড়িয়ে দিই। একসঙ্গে ১,৭০০-র বেশি গাছ লাগিয়েছি, যুক্ত হয়েছে আড়াই হাজারের বেশি শিক্ষার্থী।'),
     'Environment, Leadership', ''),
]

TOOLS = [
    (('Languages', 'প্রোগ্রামিং ভাষা'), 'Java, Python, JavaScript, C'),
    (('Web and data', 'ওয়েব ও ডেটা'), 'HTML, CSS, React, Next.js, Node.js, Spring Boot, PostgreSQL, MongoDB, Docker'),
    (('Hardware', 'যন্ত্র'), 'Arduino, Raspberry Pi, IoT circuit design'),
    (('Design and media', 'ডিজাইন ও মিডিয়া'), 'Figma, Premiere Pro'),
]

JOURNEY = [
    (('Now', 'এখন'), ('BSc in Computer Science and Engineering', 'বিএসসি, কম্পিউটার সায়েন্স অ্যান্ড ইঞ্জিনিয়ারিং'), ('Southeast University', 'সাউথইস্ট ইউনিভার্সিটি'),
     ('Object-oriented programming in Java, data and applied AI.', 'Java-তে অবজেক্ট ওরিয়েন্টেড প্রোগ্রামিং, ডেটা আর AI-এর ব্যবহার।')),
    (('2023 to now', '২০২৩ থেকে এখন'), ('Central Volunteer Lead', 'কেন্দ্রীয় স্বেচ্ছাসেবক লিড'), ('UNDP, SERAC Bangladesh, JAAGO, Dhaka Wings and others', 'UNDP, SERAC বাংলাদেশ, জাগো, ঢাকা উইংস ও অন্যান্য'),
     ('I lead volunteers on climate justice, youth and mental health, including with OAB Foundation and Lets Talk Mental Health.', 'জলবায়ু ন্যায্যতা, তরুণ আর মানসিক স্বাস্থ্য নিয়ে স্বেচ্ছাসেবকদের নেতৃত্ব দিই, OAB ফাউন্ডেশন ও Lets Talk Mental Health-সহ।')),
    (('2023 to now', '২০২৩ থেকে এখন'), ('Administrative Associate', 'অ্যাডমিনিস্ট্রেটিভ অ্যাসোসিয়েট'), ('M/S Rafim Textile Mills Ltd', 'মেসার্স রাফিম টেক্সটাইল মিলস লি.'),
     ('Payroll for more than 50 people, and the paperwork behind the supply chain.', '৫০ জনের বেশি কর্মীর বেতন আর সাপ্লাই চেইনের কাগজপত্র।')),
    (('2019 to now', '২০১৯ থেকে এখন'), ('Founder and President', 'প্রতিষ্ঠাতা ও সভাপতি'), ('Bangladesh National Coding and Robotics League', 'বাংলাদেশ ন্যাশনাল কোডিং অ্যান্ড রোবোটিক্স লিগ'),
     ('Six regional hackathons and the Girls in Code programme.', 'ছয়টা আঞ্চলিক হ্যাকাথন আর গার্লস ইন কোড কর্মসূচি।')),
    (('2020 to 2022', '২০২০ থেকে ২০২২'), ('Family care and shop operations', 'পরিবার ও দোকান সামলানো'), ('During COVID-19', 'কোভিডের সময়'),
     ("I cared for elderly relatives, ran my father's grocery store day to day and helped with logistics at a relative's textile mill.", 'বয়স্ক আত্মীয়দের দেখাশোনা, বাবার মুদি দোকান চালানো আর এক আত্মীয়ের টেক্সটাইল মিলে মালামালের কাজে সাহায্য।')),
    (('2019 to 2022', '২০১৯ থেকে ২০২২'), ('HSC, Science, GPA 5.00', 'এইচএসসি, বিজ্ঞান, জিপিএ ৫.০০'), ('Belkuchi Model College', 'বেলকুচি মডেল কলেজ'),
     ('Ranked first of 450 students. I also ran peer lessons in Physics and ICT.', '৪৫০ জনের মধ্যে প্রথম। ছোটদের পদার্থবিজ্ঞান আর আইসিটি পড়াতাম।')),
    (('2017 to 2019', '২০১৭ থেকে ২০১৯'), ('SSC, Science, GPA 5.00', 'এসএসসি, বিজ্ঞান, জিপিএ ৫.০০'), ('Shohagpur Nutanpara A.S. High School', 'সোহাগপুর নতুনপাড়া এ.এস. উচ্চ বিদ্যালয়'),
     ("Built the food-serving robot for the science fair, and the school's first official website.", 'বিজ্ঞান মেলার রোবট আর স্কুলের প্রথম ওয়েবসাইট বানাই।')),
]

RECOGNITION = [
    (('Speaker, ICCCAD and Gobeshona Global Conference', 'বক্তা, ICCCAD ও গবেষণা গ্লোবাল কনফারেন্স'), ('"Tech for Tomorrow: Leveraging AI in Locally-Led Climate Adaptation", 2025', '"Tech for Tomorrow: Leveraging AI in Locally-Led Climate Adaptation", ২০২৫')),
    (('Champion and best speaker', 'চ্যাম্পিয়ন ও সেরা বক্তা'), ('Inter-School Debate Championship, 147 teams', 'আন্তঃস্কুল বিতর্ক প্রতিযোগিতা, ১৪৭ দল')),
    (("Principal's Award", 'অধ্যক্ষের পুরস্কার'), ('First of 450 students, Belkuchi Model College, 2022', '৪৫০ জনের মধ্যে প্রথম, বেলকুচি মডেল কলেজ, ২০২২')),
    (('Top 100 Young Leaders', 'সেরা ১০০ তরুণ নেতা'), ('Belkuchi Municipality, for COVID-19 relief work', 'বেলকুচি পৌরসভা, কোভিড ত্রাণের কাজের জন্য')),
]

QUOTES = [
    ('He is the most resilient, impactful, and community-driven young leader I have ever encountered.', 'Md. Abdul Mannan Sarker', 'Principal, Belkuchi Model College'),
    ('He consistently demonstrated a blend of intellectual genius, technological ingenuity, and community-driven leadership.', 'Md. Mehedi Masud', 'Headmaster, Shohagpur Nutanpara A.S. High School'),
    ('A rare student who combines a scientific mind with a deeply compassionate heart.', 'Bedyut Kumar Saha', 'Senior Lecturer, Biology'),
    ('A true technologist, someone who sees technology as a language to solve deeply human problems.', 'Md. Azizul Islam', 'Senior Lecturer, ICT'),
    ('A master communicator, a sharp critical thinker, and a compassionate cultural leader.', 'Md. Shamsul Alam', 'Assistant Professor, English'),
]

# owner/name, English note, Bangla note. Dates are added live from GitHub.
REPOS = [('kawsermahmudemon/ai-projects', 'Seven AI projects in Python', 'Python-এ সাতটা AI প্রজেক্ট'),
         ('kawsermahmudemon/ekhari', 'Accounts for a shared mess', 'মেসের হিসাব'),
         ('kawsermahmudemon/shara', 'Sorts emergency messages by urgency', 'জরুরি বার্তা আগে-পরে সাজায়'),
         ('kawsermahmudemon/biyebari', 'Wedding planner with online invitations', 'অনলাইন দাওয়াতসহ বিয়ের আয়োজন'),
         ('kawsermahmudemon/kham', 'Study and work abroad, in order', 'গুছিয়ে বিদেশে পড়া ও কাজ'),
         ('kawsermahmudemon/garibhara', 'Desktop program for a car rental shop', 'গাড়ি ভাড়ার দোকানের ডেস্কটপ প্রোগ্রাম'),
         ('bijoymitrastartup/Car-Rental-Management-System', 'Our team project in Java', 'Java-তে আমাদের দলের প্রজেক্ট'),
         ('kawsermahmudemon/portfolio', 'This website', 'এই ওয়েবসাইট')]

# file, width / height, English caption, Bangla caption
PHOTOS = [('container', 800, 1067, 'Purbachal, Dhaka, 2026', 'পূর্বাচল, ঢাকা, ২০২৬'),
          ('print', 800, 1067, 'Kamarkhanda, Sirajganj, 2026', 'কামারখন্দ, সিরাজগঞ্জ, ২০২৬'),
          ('water', 1300, 975, 'By the water in Kamarkhanda, 2026', 'কামারখন্দে জলের ধারে, ২০২৬'),
          ('road', 800, 1067, 'On the way to Mawa, August 2026', 'মাওয়ার পথে, আগস্ট ২০২৬')]

ARTICLES = [
    dict(slug='floodwaters-to-future', date='July 2026', date_bn='জুলাই ২০২৬', iso='2026-07-01',
         title=('From Floodwaters to Future', 'বন্যার জল থেকে আগামীর দিকে'),
         sub=('How the 2014 flood led me to engineering, solar panels and a village internet line.', '২০১৪ সালের বন্যা কীভাবে আমাকে প্রকৌশল, সোলার প্যানেল আর গ্রামের ইন্টারনেটের দিকে নিয়ে গেল।'),
         body='''<p>My earliest memory is not of a toy or a game, but of a river. The catastrophic flood of 2014 was a pivotal moment in my life. As the murky water devoured our home, I lost a fundamental belief in a secure world. However, out of that destruction grew a relentless drive to build.</p>
<h2>The turning point</h2>
<p>In the wake of the disaster, the insecurities born from my rural background surfaced through cruel remarks. The pain was real, but my mother pushed me forward: "You will not wait for a chance," she told me with an unyielding gaze. "You will create it."</p>
<p>That command became my new purpose. I took on a challenge that seemed impossible: solving the lack of electricity and internet that disconnected us from the world. I proposed installing solar panels and worked with an ISP to extend their network, bringing modern education to thousands in my village.</p>
<blockquote>This is my true identity: a boy who used his passion for technology to uplift his entire community.</blockquote>
<h2>Engineering for the people</h2>
<p>This led me to my philosophy: technology is most powerful when it acts as a bridge for social equity and resilience. Whether I am building a maternal health tech prototype for rural women or an autonomous food-serving robot, engineering must serve humanity. Every line of code, every circuit, and every community initiative is an opportunity to empower those who need it most.</p>'''),
    dict(slug='national-coding-robotics-league', date='June 2026', date_bn='জুন ২০২৬', iso='2026-06-01',
         title=('Building a National Coding League', 'একটা জাতীয় কোডিং লিগ গড়া'),
         sub=('Six hackathons, 600 students, and what it takes to start far from the tech hubs.', 'ছয়টা হ্যাকাথন, ৬০০ শিক্ষার্থী, আর প্রযুক্তির শহর থেকে দূরে শুরু করার গল্প।'),
         body='''<p>When I founded the Bangladesh National Coding &amp; Robotics League (NCRL), I had one goal: democratize technology education for students who, like me, grew up outside the tech hubs.</p>
<h2>The growth</h2>
<p>What started as a small initiative quickly ballooned. We organized 6 regional hackathons and directly impacted over 600 students. But the ripple effect was much larger. Through our digital campaigns, school outreach, and the "Girls in Code" initiative, our network reach exceeded 150,000 individuals across the country.</p>
<p>Building this wasn't just about teaching Python or C++. It was about breaking the mental barrier that rural students face when looking at modern technology. Today, seeing those students build their own apps and robotics projects is the greatest reward I could ask for.</p>'''),
]
