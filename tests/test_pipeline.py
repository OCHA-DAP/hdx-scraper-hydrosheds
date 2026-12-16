from os.path import join

from hdx.utilities.downloader import Download
from hdx.utilities.path import temp_dir
from hdx.utilities.retriever import Retrieve

from hdx.scraper.hydrosheds.pipeline import Pipeline


class TestPipeline:
    def test_pipeline(
        self, configuration, read_dataset, fixtures_dir, input_dir, config_dir
    ):
        with temp_dir(
            "TestHydrosheds",
            delete_on_success=True,
            delete_on_failure=False,
        ) as tempdir:
            with Download(user_agent="test") as downloader:
                retriever = Retrieve(
                    downloader=downloader,
                    fallback_dir=tempdir,
                    saved_dir=input_dir,
                    temp_dir=tempdir,
                    save=False,
                    use_saved=True,
                )
                pipeline = Pipeline(configuration, retriever, tempdir)
                countries = ["BFA"]
                global_boundaries = pipeline.get_global_boundaries(countries)
                processed_data, tech_doc = pipeline.process_data(global_boundaries)

                dataset = pipeline.generate_dataset(
                    "BFA", processed_data["BFA"], tech_doc
                )
                dataset.update_from_yaml(
                    path=join(config_dir, "hdx_dataset_static.yaml")
                )
                assert dataset == {
                    "name": "hydroatlas-bfa",
                    "title": "Burkina Faso - HydroATLAS Rivers, Lakes and Sub-Basins",
                    "dataset_date": "[2000-01-01T00:00:00 TO 2019-12-31T23:59:59]",
                    "tags": [
                        {
                            "name": "hydrology",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                        {
                            "name": "rivers",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                        {
                            "name": "geodata",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                        {
                            "name": "environment",
                            "vocabulary_id": "b891512e-9516-4bf5-962a-7a289772a2a1",
                        },
                    ],
                    "subnational": "1",
                    "groups": [{"name": "bfa"}],
                    "methodology": "Other",
                    "methodology_other": "See [technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroATLAS_TechDoc_v10_1.pdf) for more information.",
                    "license_id": "cc-by",
                    "dataset_source": "HydroSHEDS",
                    "package_creator": "HDX Data Systems Team",
                    "private": False,
                    "maintainer": "aa13de36-28c5-47a7-8d0b-6d7c754ba8c8",
                    "owner_org": "34bbc47e-e7f0-460b-a8f5-0cf6dddd3c2d",
                    "data_update_frequency": -2,
                    "notes": "[HydroATLAS](https://www.hydrosheds.org/hydroatlas) offers a global compendium of hydro-environmental characteristics for all sub-basins of HydroBASINS, all river reaches of HydroRIVERS, and all lake polygons of HydroLAKES.\n\nThe HydroATLAS database is divided into three distinct sub-datasets: BasinATLAS, RiverATLAS, and LakeATLAS which represent sub-basin delineations (polygons), the river network (lines), and lake shorelines (polygons), respectively. In total, HydroATLAS contains 1.0 million sub-basins, 8.5 million river reaches, and 1.4 million lakes.\n\nHydroATLAS has been created by compiling and re-formatting a wide range of hydro-environmental attributes derived from existing global datasets in a consistent and organized manner. The resulting data compendium offers attributes grouped in seven categories: hydrology; physiography; climate; land cover & use; soils & geology; and anthropogenic influences. For each of the three sub-datasets, HydroATLAS contains 56 hydro-environmental variables, partitioned into 281 individual attributes.\n",
                }

                resources = dataset.get_resources()
                assert resources == [
                    {
                        "name": "bfa_basinatlas.gpkg",
                        "description": "A series of polygons depicting the country’s sub-basins, taken from global BasinATLAS v10 data.",
                        "format": "geopackage",
                    },
                    {
                        "name": "bfa_lakeatlas.gpkg",
                        "description": "A polygon representation of the country’s lakes, taken from global LakeATLAS v10 data.",
                        "format": "geopackage",
                    },
                    {
                        "name": "bfa_riveratlas.gpkg",
                        "description": "A line network of the country’s rivers and streams, taken from global RiverATLAS v10 data.",
                        "format": "geopackage",
                    },
                    {
                        "name": "HydroATLAS_TechDoc_v10_1.pdf",
                        "description": "Technical documentation",
                        "format": "pdf",
                    },
                ]
