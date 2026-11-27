from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Musica',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=50)),
                ('artista', models.CharField(max_length=50)),
                ('estilo', models.CharField(choices=[('pop', '🎤 Pop'), ('rock', '🎸 Rock'), ('samba', '🥁 Samba'), ('mpb', '🎶 MPB'), ('sertanejo', '🤠 Sertanejo'), ('eletronica', '🎧 Eletrônica'), ('rap', '🎙️ Rap')], max_length=20)),
                ('duracao', models.PositiveIntegerField(default=3)),
                ('descricao', models.TextField(blank=True)),
                ('reproducoes', models.PositiveIntegerField(default=0)),
            ],
            options={
                'verbose_name': 'música',
                'verbose_name_plural': 'músicas',
            },
        ),
    ]
