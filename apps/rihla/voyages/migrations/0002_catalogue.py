from django.db import migrations


def seed(apps, schema_editor):
    Trip = apps.get_model("voyages", "Trip")
    for item in [{'name': 'Monastir', 'kind': 'Mer', 'photo': 'monastir', 'days': 2, 'price': 210, 'route': ['Visite du ribat et promenade le long des remparts.', 'Balade à la marina et après-midi sur la plage de la Falaise.']}, {'name': 'Sousse', 'kind': 'Patrimoine', 'photo': 'medina', 'days': 2, 'price': 195, 'route': ['Parcours dans les souks de la médina et visite du ribat.', 'Découverte des mosaïques au musée archéologique et balade à Bou Jaafar.']}, {'name': 'Mahdia', 'kind': 'Mer', 'photo': 'harbour', 'days': 2, 'price': 200, 'route': ['Entrée par la Skifa El Kahla et balade dans la vieille ville.', 'Matinée au port de pêche et promenade au cap Afrique.']}, {'name': 'Djerba', 'kind': 'Mer', 'photo': 'island', 'days': 3, 'price': 350, 'route': ['Marché et ateliers de Houmt Souk.', 'Balade à Erriadh et découverte des fresques de Djerbahood.', 'Matinée à la plage et visite des potiers de Guellala.']}, {'name': 'Sidi Bou Saïd', 'kind': 'Mer', 'photo': 'coast', 'days': 2, 'price': 180, 'route': ['Balade dans les ruelles blanches et bleues, puis coucher de soleil sur le golfe.', 'Matinée au port et pause au café sur la colline.']}, {'name': 'Tozeur', 'kind': 'Désert', 'photo': 'sand', 'days': 3, 'price': 320, 'route': ['Découverte des façades de briques du vieux Tozeur.', 'Promenade dans la palmeraie et excursion vers les dunes.', 'Lever de soleil et retour par le Chott el-Jérid.']}, {'name': 'Tabarka', 'kind': 'Nature', 'photo': 'forest', 'days': 2, 'price': 210, 'route': ['Sentier côtier vers les Aiguilles et promenade au vieux port.', 'Randonnée dans les collines boisées de Kroumirie.']}]:
        Trip.objects.using(schema_editor.connection.alias).get_or_create(name=item["name"], defaults=item)


class Migration(migrations.Migration):
    dependencies = [("voyages", "0001_initial")]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
