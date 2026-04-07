#!/usr/bin/env python
"""
Setup script for Shree Adarsh Lokvikas Django project.
Run: python setup.py
This will:
  1. Run migrations
  2. Create a superuser (admin / Adarsh2026)
  3. Load sample data (branches, schemes, notices, settings)
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'patsanstha.settings')

def main():
    try:
        django.setup()
    except Exception as e:
        print(f"❌ Django setup failed: {e}")
        print("Run: pip install django pillow")
        sys.exit(1)

    from django.core.management import call_command
    from django.contrib.auth import get_user_model

    print("🔄 Running migrations...")
    call_command('migrate', verbosity=0)
    print("✅ Migrations done.")

    # Create superuser
    User = get_user_model()
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@adarsh.com', 'Adarsh2026')
        print("✅ Admin user created → username: admin | password: Adarsh2026")
    else:
        print("ℹ️  Admin user already exists.")

    # Load sample data
    from main.models import Branch, LoanScheme, Notice, SiteSettings

    # Site Settings
    SiteSettings.objects.update_or_create(pk=1, defaults={
        'notice_text': '🎉 घरबसल्या IMPS/RTGS/NEFT + मोबाईल अॅप सुविधा! ग्राहक सेवा: 9404036354',
        'customer_service_phone': '9404036354',
        'email': 'shreeadarshlokvikas@gmail.com',
        'address': 'माऊली कॉम्प्लेक्स, जवाहर कॉलनी रोड, दुर्गा माता मंदिराजवळ, विष्णुनगर, छत्रपती संभाजीनगर',
        'office_hours': 'सोमवार ते शनिवार: सकाळी ९:३० ते संध्याकाळी ५:३०',
        'tagline': 'प्रत्येक घरासाठी,\nघरातील प्रत्येकासाठी...',
    })
    print("✅ Site settings loaded.")

    # Branches
    branches_data = [
        dict(name='विष्णुनगर', name_en='Vishnunagar', address='माऊली कॉम्प्लेक्स, जवाहर कॉलनी रोड, दुर्गा माता मंदिराजवळ', phone='9403044947', is_main=True),
        dict(name='गुलमंडी', name_en='Gulmandi', address='गुलमंडी, औरंगाबाद', phone='9404036354', is_main=False),
        dict(name='फुलंब्री', name_en='Phulambri', address='फुलंब्री, औरंगाबाद', phone='9403038950', is_main=False),
        dict(name='पिशोर', name_en='Pishor', address='पिशोर, औरंगाबाद', phone='9403038436', is_main=False),
        dict(name='लिंबाजी चिंचोली', name_en='Limbaji Chincholi', address='लिंबाजी चिंचोली, औरंगाबाद', phone='9403038643', is_main=False),
    ]
    if not Branch.objects.exists():
        for b in branches_data:
            Branch.objects.create(**b)
        print(f"✅ {len(branches_data)} branches loaded.")
    else:
        print("ℹ️  Branches already exist.")

    # Loan Schemes
    schemes_data = [
        dict(name='मुदत ठेव तारण कर्ज', scheme_type='loan', icon='🏦', description='आपल्या मुदत ठेवीवर आकर्षक व्याजदराने तात्काळ कर्ज उपलब्ध', interest_rate='१०% प्रति वर्ष', is_featured=True, order=1),
        dict(name='स्थावर मालमत्ता तारण कर्ज', scheme_type='loan', icon='🏠', description='घर, प्लॉट किंवा मालमत्तेवर विश्वासार्ह कर्ज सुविधा', interest_rate='११% प्रति वर्ष', is_featured=True, order=2),
        dict(name='सोने-चांदी तारण कर्ज', scheme_type='loan', icon='💍', description='सोने-चांदी जडतेवर कमी व्याजदरात त्वरित कर्ज', interest_rate='१२% प्रति वर्ष', is_featured=False, order=3),
        dict(name='गरजवंताना तात्काळ कर्ज', scheme_type='loan', icon='⚡', description='आपत्कालीन गरजांसाठी वेगवान आणि सोपी कर्ज प्रक्रिया', interest_rate='१३% प्रति वर्ष', is_featured=True, order=4),
        dict(name='बचत ठेव योजना', scheme_type='deposit', icon='💰', description='दररोज बचत करा आणि उत्तम व्याज मिळवा', interest_rate='५.५% प्रति वर्ष', is_featured=True, order=5),
        dict(name='मुदत ठेव योजना', scheme_type='deposit', icon='📅', description='निश्चित मुदतीसाठी उच्च व्याजदर', interest_rate='८% ते ९% प्रति वर्ष', is_featured=False, order=6),
        dict(name='श्री आदर्श संचय ठेव योजना', scheme_type='deposit', icon='🌟', description='दीर्घकालीन गुंतवणुकीसाठी विशेष योजना', interest_rate='९.५% प्रति वर्ष', is_featured=False, order=7),
        dict(name='श्री आदर्श कल्पवृक्ष ठेव योजना', scheme_type='deposit', icon='🌳', description='आपल्या स्वप्नांसाठी कल्पवृक्षासारखी योजना', interest_rate='१०% प्रति वर्ष', is_featured=False, order=8),
    ]
    if not LoanScheme.objects.exists():
        for s in schemes_data:
            LoanScheme.objects.create(**s)
        print(f"✅ {len(schemes_data)} schemes loaded.")
    else:
        print("ℹ️  Schemes already exist.")

    # Sample Notice
    if not Notice.objects.exists():
        Notice.objects.create(title='🎉 नवीन योजना सुरू — श्री आदर्श कल्पवृक्ष ठेव योजना! आजच अर्ज करा.')
        print("✅ Sample notice loaded.")

    print("\n" + "="*55)
    print("🚀 Setup complete! Run the server:")
    print("   python manage.py runserver")
    print("\n🌐 Website:      http://127.0.0.1:8000/")
    print("🔐 Admin Panel:  http://127.0.0.1:8000/admin-panel/login/")
    print("   Username: admin  |  Password: Adarsh2026")
    print("="*55)

if __name__ == '__main__':
    main()
