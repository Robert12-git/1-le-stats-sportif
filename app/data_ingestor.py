"""Module for data processing and reading csv file"""

from logging.handlers import RotatingFileHandler
import json
import pandas  # type: ignore

class DataIngestor:
    """Operational class, get data from csv and perform data processing"""

    def __init__(self, csv_path: str):
        self.valid_questions = [
            'Percent of adults aged 18 years and older who have an overweight classification',
            'Percent of adults aged 18 years and older who have obesity',
            'Percent of adults who engage in no leisure-time physical activity',
            'Percent of adults who report consuming fruit less than one time daily',
            'Percent of adults who report consuming vegetables less than one time daily',
            'Percent of adults who achieve at least 150 minutes a week of moderate-intensity aerobic physical activity or 75 minutes a week of vigorous-intensity aerobic activity (or an equivalent combination)',
            'Percent of adults who achieve at least 150 minutes a week of moderate-intensity aerobic physical activity or 75 minutes a week of vigorous-intensity aerobic physical activity and engage in muscle-strengthening activities on 2 or more days a week',
            'Percent of adults who achieve at least 300 minutes a week of moderate-intensity aerobic physical activity or 150 minutes a week of vigorous-intensity aerobic activity (or an equivalent combination)',
            'Percent of adults who engage in muscle-strengthening activities on 2 or more days a week'
        ]

        self.questions_best_is_min = [
            'Percent of adults aged 18 years and older who have an overweight classification',
            'Percent of adults aged 18 years and older who have obesity',
            'Percent of adults who engage in no leisure-time physical activity',
            'Percent of adults who report consuming fruit less than one time daily',
            'Percent of adults who report consuming vegetables less than one time daily'
        ]

        self.questions_best_is_max = [
            'Percent of adults who achieve at least 150 minutes a week of moderate-intensity aerobic physical activity or 75 minutes a week of vigorous-intensity aerobic activity (or an equivalent combination)',
            'Percent of adults who achieve at least 150 minutes a week of moderate-intensity aerobic physical activity or 75 minutes a week of vigorous-intensity aerobic physical activity and engage in muscle-strengthening activities on 2 or more days a week',
            'Percent of adults who achieve at least 300 minutes a week of moderate-intensity aerobic physical activity or 150 minutes a week of vigorous-intensity aerobic activity (or an equivalent combination)',
            'Percent of adults who engage in muscle-strengthening activities on 2 or more days a week',
        ]

        with open(csv_path, encoding='utf-8') as file:
            self.data = pandas.read_csv(file)

    def states_mean(self, job_id, args):
        """calculate states_mean"""
        question = args[0]
        best_is_min = question in self.questions_best_is_min
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=best_is_min)

        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result.to_json())
            file.close()

        return json.loads(result.to_json())

    def state_mean(self, job_id, args):
        """calculate state_mean"""
        question = args[0]
        state = args[1]
        best_is_min = question in self.questions_best_is_min
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=best_is_min)

        result = result.filter(like=state, axis=0)
        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result.to_json())
            file.close()

        return json.loads(result.to_json())

    def best5(self, job_id, args):
        """calculate best 5 countries"""
        question = args[0]
        best_is_min = question in self.questions_best_is_min
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=best_is_min)

        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result[:5].to_json())
            file.close()

        return json.loads(result[:5].to_json())

    def worst5(self, job_id, args):
        """calculate worst 5 countries"""
        question = args[0]
        best_is_min = question in self.questions_best_is_min
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=not best_is_min)

        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result[:5].to_json())
            file.close()

        return json.loads(result[:5].to_json())

    def global_mean(self, job_id, args):
        """calculate global_mean"""
        question = args[0]
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        result = mean_states['Data_Value'].mean()

        result = {"global_mean": result}
        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(json.dumps(result))
            file.close()

        return json.loads(json.dumps(result))

    def diff_from_mean(self, job_id, args):
        """calculate differences from global_mean for each country"""
        question = args[0]
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        global_mean_value = mean_states['Data_Value'].mean()

        best_is_min = question in self.questions_best_is_min
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=best_is_min)

        diff_means = result.sub(global_mean_value)
        diff_means = diff_means.mul(-1)
        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(diff_means.to_json())
            file.close()

        return json.loads(diff_means.to_json())

    def state_diff_from_mean(self, job_id, args):
        """calculate differences from global_mean for one country"""
        question = args[0]
        state = args[1]
        mask = self.data['Question'].isin([question])
        mean_states = self.data[mask]
        global_mean_value = mean_states['Data_Value'].mean()

        best_is_min = question in self.questions_best_is_min
        result = mean_states.groupby('LocationDesc')[
            'Data_Value'].mean().sort_values(ascending=best_is_min)

        diff_means = result.sub(global_mean_value)
        diff_means = diff_means.mul(-1)
        result = diff_means.filter(like=state, axis=0)
        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result.to_json())
            file.close()

        return json.loads(result.to_json())

    def mean_by_category(self, job_id, args):
        """calculate mean by category for all countries"""
        question = args[0]
        mask = self.data['Question'].isin([question])
        filtered_by_question = self.data[mask]
        result = filtered_by_question.groupby(
            ['LocationDesc', 'StratificationCategory1', 'Stratification1'])['Data_Value'].mean()

        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(result.to_json())
            file.close()

        return json.loads(result.to_json())

    def state_mean_by_category(self, job_id, args):
        """calculate mean by category for a country"""
        question = args[0]
        state = args[1]
        mask = self.data['Question'].isin([question])
        filtered_by_question = self.data[mask]
        result = filtered_by_question.groupby(
            ['LocationDesc', 'StratificationCategory1', 'Stratification1'])['Data_Value'].mean()

        result = result.filter(like=state, axis=0).droplevel(0)
        result_json = json.loads(json.loads(json.dumps(result.to_json())))
        res = {state: result_json}

        with open(f'./results/{job_id}', 'w', encoding='utf-8') as file:
            file.write(json.dumps(res))
            file.close()

        return res
