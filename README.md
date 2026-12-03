# Coleoptera ORdb

A modular web database for coleopteran odorant receptor (OR) sequences, predicted structures, candidate volatile organic compounds (VOCs), and molecular docking results. The current project is built with **Django 4.2** and **SQLite**.

## Repository contents

- `schema.sql` — SQLite database schema only; no data are included.
- `sample_data_coleoptera.xlsx` — real example data for *Tribolium castaneum* (red flour beetle): one species and genome record, five OR/Orco sequences, one diet annotation, ten VOCs covering ten functional groups, and forty linked docking-score and conformer-path records. Orco is sequence-only and has no docking records.
- `import_excel.py` — imports a completed Excel workbook into the SQLite database.
- `genome/`, `protein/`, `voc/`, and `docking/` — Django applications for the four data modules.
- `requirements.txt` — Python dependencies.

The local `db.sqlite3` file is excluded from Git tracking. Users can create a fresh database from the Django migrations and import the supplied example workbook.

## Database structure

The current schema contains seven core data tables:

| Module | Table | Content | Key or relationship |
|---|---|---|---|
| Protein | `SpeciesInfo` | Species identifiers and abbreviations | `assembly_id` |
| Genome | `GenomeInfo` | Genome assembly and assembly statistics | `assembly_id` |
| Protein | `SequenceInfo` | OR sequences and predicted-structure paths | `seq_name` |
| Genome | `FoodLabelAnnotation` | Adult/larval diet and Orco annotations | One-to-one relationship with `GenomeInfo` |
| VOC | `VocInfo` | Compound identifiers, properties, and structures | `cid` |
| Docking | `DOCK38_DOCK_SCORE` | Receptor–ligand docking scores | `protein_name + cid` |
| Docking | `DOCK38_VOC_MOL2` | Docked ligand conformer paths | `protein_name + cid` |

`assembly_id` links species, genomes, protein sequences, and diet annotations. Docking records are linked to receptor sequences and candidate compounds through `protein_name` and `cid`.

## Quick start

Python 3.10 or a compatible later version is recommended.

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python import_excel.py sample_data_coleoptera.xlsx
python manage.py runserver
```

### macOS or Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python import_excel.py sample_data_coleoptera.xlsx
python manage.py runserver
```

After starting the development server, open:

- Home page: <http://127.0.0.1:8000/>
- Administration page: <http://127.0.0.1:8000/admin/>

To inspect the SQLite schema directly, run:

```bash
sqlite3 new_database.sqlite3 < schema.sql
```

The schema file is provided for inspection and compatibility checks. For this Django project, `python manage.py migrate` is the recommended way to initialize the application database.

## Using your own data

1. Use the sheets and column names in `sample_data_coleoptera.xlsx` as the input template.
2. Keep `assembly_id`, `seq_name`, `protein_name`, and `cid` consistent across sheets.
3. Run `python import_excel.py your_data.xlsx` after database initialization.
4. Back up the local database before importing new or replacement data.

## Correspondence

**Yangming Yin**  
School of Life Science and Technology  
Northwestern Polytechnical University  
Xi'an, China  
Email: [yinyangming@nwpu.edu.cn](mailto:yinyangming@nwpu.edu.cn)

## Project link

After the repository is published, replace the placeholder below with its permanent URL:

`https://github.com/<your-username>/coleoptera-ordb`
