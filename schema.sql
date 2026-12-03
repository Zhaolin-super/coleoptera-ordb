-- Coleoptera ORdb SQLite schema
-- Structure only; no data included.

CREATE TABLE "DOCK38_DOCK_SCORE" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "protein_name" varchar(128) NOT NULL, "cid" varchar(64) NOT NULL, "score" real NOT NULL, CONSTRAINT "uniq_dockscore_protein_cid" UNIQUE ("protein_name", "cid"));

CREATE TABLE "DOCK38_VOC_MOL2" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "protein_name" varchar(128) NOT NULL, "cid" varchar(64) NOT NULL, "mol2_file" varchar(255) NOT NULL, CONSTRAINT "uniq_mol2_protein_cid" UNIQUE ("protein_name", "cid"));

CREATE TABLE "FoodLabelAnnotation" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "name" varchar(255) NOT NULL, "abbr" varchar(32) NOT NULL, "complete_normal_count" integer NULL, "tmvec_or" integer NULL, "larval" varchar(255) NOT NULL, "adult" varchar(255) NOT NULL, "orco" varchar(255) NOT NULL, "updated_at" datetime NOT NULL, "genome_id" bigint NOT NULL UNIQUE REFERENCES "GenomeInfo" ("id") DEFERRABLE INITIALLY DEFERRED);

CREATE TABLE "GenomeInfo" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "assembly_id" varchar(64) NOT NULL UNIQUE, "name" varchar(255) NOT NULL, "genome_size" bigint NULL, "total_ungapped_length" bigint NULL, "number_of_chromosomes" integer NULL, "number_of_organelles" integer NULL, "number_of_scaffolds" integer NULL, "scaffold_n50" bigint NULL, "scaffold_l50" integer NULL, "number_of_contigs" integer NULL, "contig_n50" bigint NULL, "contig_l50" integer NULL, "gc_percent" real NULL, "genome_coverage" varchar(64) NOT NULL, "assembly_level" varchar(32) NOT NULL, "view_sequences" text NOT NULL, "ncbi_taxonomy_id" integer NULL, "current_name" varchar(255) NOT NULL, "genome_date" date NULL, "lineage_cellularroot" varchar(255) NOT NULL, "lineage_superkingdom" varchar(255) NOT NULL, "lineage_kingdom" varchar(255) NOT NULL, "lineage_phylum" varchar(255) NOT NULL, "lineage_subphylum" varchar(255) NOT NULL, "lineage_class" varchar(255) NOT NULL, "lineage_subclass" varchar(255) NOT NULL, "lineage_order" varchar(255) NOT NULL, "lineage_suborder" varchar(255) NOT NULL, "lineage_infraorder" varchar(255) NOT NULL, "lineage_family" varchar(255) NOT NULL, "lineage_subfamily" varchar(255) NOT NULL, "lineage_tribe" varchar(255) NOT NULL, "lineage_subtribe" varchar(255) NOT NULL, "lineage_genus" varchar(255) NOT NULL, "lineage_species" varchar(255) NOT NULL);

CREATE TABLE "SequenceInfo" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "seq_name" varchar(128) NOT NULL UNIQUE, "cds_sequence" text NOT NULL, "protein_sequence" text NOT NULL, "pdb_file" varchar(255) NOT NULL, "species_id" bigint NOT NULL REFERENCES "SpeciesInfo" ("id") DEFERRABLE INITIALLY DEFERRED);

CREATE TABLE "SpeciesInfo" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "assembly_id" varchar(64) NOT NULL UNIQUE, "name" varchar(255) NOT NULL, "abbr" varchar(32) NOT NULL);

CREATE TABLE "VocInfo" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "cid" varchar(64) NOT NULL UNIQUE, "compound_name" varchar(255) NOT NULL, "datas_create" date NULL, "datas_modify" date NULL, "label" varchar(255) NOT NULL, "molecular_formula" varchar(128) NOT NULL, "molecular_weight" varchar(64) NOT NULL, "pubchem_cid" integer NULL, "smiles" text NOT NULL, "smiles_pubchem" text NOT NULL, "synonyms_name1" varchar(255) NOT NULL, "synonyms_name2" varchar(255) NOT NULL, "synonyms_name3" varchar(255) NOT NULL, "synonyms_name4" varchar(255) NOT NULL, "synonyms_name5" varchar(255) NOT NULL, "cas_num1" varchar(64) NOT NULL, "cas_num2" varchar(64) NOT NULL, "cas_num3" varchar(64) NOT NULL, "db2_file" varchar(255) NOT NULL, "sdf_file" varchar(255) NOT NULL, "pdbqt_file" varchar(255) NOT NULL, "png_file" varchar(255) NOT NULL);

CREATE TABLE "auth_group" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "name" varchar(150) NOT NULL UNIQUE);

CREATE TABLE "auth_group_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);

CREATE TABLE "auth_permission" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "content_type_id" integer NOT NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "codename" varchar(100) NOT NULL, "name" varchar(255) NOT NULL);

CREATE TABLE "auth_user" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "password" varchar(128) NOT NULL, "last_login" datetime NULL, "is_superuser" bool NOT NULL, "username" varchar(150) NOT NULL UNIQUE, "last_name" varchar(150) NOT NULL, "email" varchar(254) NOT NULL, "is_staff" bool NOT NULL, "is_active" bool NOT NULL, "date_joined" datetime NOT NULL, "first_name" varchar(150) NOT NULL);

CREATE TABLE "auth_user_groups" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "group_id" integer NOT NULL REFERENCES "auth_group" ("id") DEFERRABLE INITIALLY DEFERRED);

CREATE TABLE "auth_user_user_permissions" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "permission_id" integer NOT NULL REFERENCES "auth_permission" ("id") DEFERRABLE INITIALLY DEFERRED);

CREATE TABLE "django_admin_log" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "object_id" text NULL, "object_repr" varchar(200) NOT NULL, "action_flag" smallint unsigned NOT NULL CHECK ("action_flag" >= 0), "change_message" text NOT NULL, "content_type_id" integer NULL REFERENCES "django_content_type" ("id") DEFERRABLE INITIALLY DEFERRED, "user_id" integer NOT NULL REFERENCES "auth_user" ("id") DEFERRABLE INITIALLY DEFERRED, "action_time" datetime NOT NULL);

CREATE TABLE "django_content_type" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app_label" varchar(100) NOT NULL, "model" varchar(100) NOT NULL);

CREATE TABLE "django_migrations" ("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, "app" varchar(255) NOT NULL, "name" varchar(255) NOT NULL, "applied" datetime NOT NULL);

CREATE TABLE "django_session" ("session_key" varchar(40) NOT NULL PRIMARY KEY, "session_data" text NOT NULL, "expire_date" datetime NOT NULL);

CREATE INDEX "SequenceInfo_species_id_83098b0a" ON "SequenceInfo" ("species_id");

CREATE INDEX "auth_group_permissions_group_id_b120cbf9" ON "auth_group_permissions" ("group_id");

CREATE UNIQUE INDEX "auth_group_permissions_group_id_permission_id_0cd325b0_uniq" ON "auth_group_permissions" ("group_id", "permission_id");

CREATE INDEX "auth_group_permissions_permission_id_84c5c92e" ON "auth_group_permissions" ("permission_id");

CREATE INDEX "auth_permission_content_type_id_2f476e4b" ON "auth_permission" ("content_type_id");

CREATE UNIQUE INDEX "auth_permission_content_type_id_codename_01ab375a_uniq" ON "auth_permission" ("content_type_id", "codename");

CREATE INDEX "auth_user_groups_group_id_97559544" ON "auth_user_groups" ("group_id");

CREATE INDEX "auth_user_groups_user_id_6a12ed8b" ON "auth_user_groups" ("user_id");

CREATE UNIQUE INDEX "auth_user_groups_user_id_group_id_94350c0c_uniq" ON "auth_user_groups" ("user_id", "group_id");

CREATE INDEX "auth_user_user_permissions_permission_id_1fbb5f2c" ON "auth_user_user_permissions" ("permission_id");

CREATE INDEX "auth_user_user_permissions_user_id_a95ead1b" ON "auth_user_user_permissions" ("user_id");

CREATE UNIQUE INDEX "auth_user_user_permissions_user_id_permission_id_14a6b632_uniq" ON "auth_user_user_permissions" ("user_id", "permission_id");

CREATE INDEX "django_admin_log_content_type_id_c4bce8eb" ON "django_admin_log" ("content_type_id");

CREATE INDEX "django_admin_log_user_id_c564eba6" ON "django_admin_log" ("user_id");

CREATE UNIQUE INDEX "django_content_type_app_label_model_76bd3d3b_uniq" ON "django_content_type" ("app_label", "model");

CREATE INDEX "django_session_expire_date_a5c62663" ON "django_session" ("expire_date");

CREATE INDEX "idx_dockscore_query" ON "DOCK38_DOCK_SCORE" ("protein_name", "cid");

