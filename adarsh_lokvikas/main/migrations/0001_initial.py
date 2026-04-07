from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Branch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='शाखेचे नाव')),
                ('name_en', models.CharField(blank=True, max_length=200, verbose_name='Branch Name (English)')),
                ('address', models.TextField(verbose_name='पत्ता')),
                ('phone', models.CharField(max_length=15, verbose_name='फोन नंबर')),
                ('is_main', models.BooleanField(default=False, verbose_name='मुख्य शाखा?')),
                ('is_active', models.BooleanField(default=True, verbose_name='सक्रिय?')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'शाखा', 'verbose_name_plural': 'शाखा', 'ordering': ['-is_main', 'name']},
        ),
        migrations.CreateModel(
            name='LoanScheme',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=300, verbose_name='योजनेचे नाव')),
                ('scheme_type', models.CharField(choices=[('loan', 'कर्ज योजना'), ('deposit', 'ठेव योजना')], max_length=20, verbose_name='प्रकार')),
                ('icon', models.CharField(default='🏦', max_length=10, verbose_name='आयकॉन (Emoji)')),
                ('description', models.TextField(verbose_name='वर्णन')),
                ('interest_rate', models.CharField(blank=True, max_length=50, verbose_name='व्याज दर')),
                ('duration', models.CharField(blank=True, max_length=100, verbose_name='कालावधी')),
                ('min_amount', models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, verbose_name='किमान रक्कम (₹)')),
                ('max_amount', models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, verbose_name='कमाल रक्कम (₹)')),
                ('is_featured', models.BooleanField(default=False, verbose_name='विशेष योजना?')),
                ('is_active', models.BooleanField(default=True, verbose_name='सक्रिय?')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='क्रम')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'योजना', 'verbose_name_plural': 'योजना', 'ordering': ['order', 'name']},
        ),
        migrations.CreateModel(
            name='Notice',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=500, verbose_name='सूचना शीर्षक')),
                ('content', models.TextField(blank=True, verbose_name='तपशील')),
                ('is_active', models.BooleanField(default=True, verbose_name='सक्रिय?')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'सूचना', 'verbose_name_plural': 'सूचना', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='ContactEnquiry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='नाव')),
                ('mobile', models.CharField(max_length=15, verbose_name='मोबाईल')),
                ('subject', models.CharField(blank=True, choices=[('account', 'खाते उघडणे'), ('loan', 'कर्ज चौकशी'), ('scheme', 'योजना माहिती'), ('other', 'इतर')], max_length=50, verbose_name='विषय')),
                ('message', models.TextField(verbose_name='संदेश')),
                ('status', models.CharField(choices=[('new', 'नवीन'), ('read', 'वाचले'), ('replied', 'उत्तर दिले'), ('closed', 'बंद')], default='new', max_length=20, verbose_name='स्थिती')),
                ('admin_note', models.TextField(blank=True, verbose_name='Admin नोट')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'चौकशी', 'verbose_name_plural': 'चौकशी', 'ordering': ['-created_at']},
        ),
        migrations.CreateModel(
            name='SiteSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('notice_text', models.CharField(default='घरबसल्या IMPS/RTGS/NEFT + मोबाईल अॅप सुविधा! ग्राहक सेवा: 9404036354', max_length=500, verbose_name='नोटीस बार मजकूर')),
                ('customer_service_phone', models.CharField(default='9404036354', max_length=15, verbose_name='ग्राहक सेवा फोन')),
                ('email', models.EmailField(default='shreeadarshlokvikas@gmail.com', max_length=254, verbose_name='ईमेल')),
                ('address', models.TextField(default='माऊली कॉम्प्लेक्स, जवाहर कॉलनी रोड, विष्णुनगर, छत्रपती संभाजीनगर', verbose_name='मुख्य पत्ता')),
                ('office_hours', models.CharField(default='सोमवार ते शनिवार: सकाळी ९:३० ते संध्याकाळी ५:३०', max_length=200, verbose_name='कार्यालय वेळ')),
                ('tagline', models.CharField(default='प्रत्येक घरासाठी, घरातील प्रत्येकासाठी...', max_length=300, verbose_name='टॅगलाईन')),
            ],
            options={'verbose_name': 'साइट सेटिंग्स', 'verbose_name_plural': 'साइट सेटिंग्स'},
        ),
        migrations.CreateModel(
            name='GalleryImage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='शीर्षक')),
                ('image', models.ImageField(upload_to='gallery/', verbose_name='फोटो')),
                ('is_active', models.BooleanField(default=True, verbose_name='सक्रिय?')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='क्रम')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={'verbose_name': 'गॅलरी फोटो', 'verbose_name_plural': 'गॅलरी', 'ordering': ['order', '-created_at']},
        ),
    ]
