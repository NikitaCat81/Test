import os
import pandas as pd
import random
import vk_api

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "ads_data_121288 - ads_data_121288.csv")

df = pd.read_csv(csv_path)

views_01 = df.query("event == 'view' and date == '2019-04-01'")["time"].count()
cliks_01 = df.query("event == 'click' and date == '2019-04-01'")["time"].count()

views_02 = df.query("event == 'view' and date == '2019-04-02'")["time"].count()
cliks_02 = df.query("event == 'click' and date == '2019-04-02'")["time"].count()

ctr_01 = cliks_01 / views_01 * 100
ctr_02 = cliks_02 / views_02 * 100

cost_01 = (df.query("date == '2019-04-01'")["ad_cost"].unique() / 1000 *  views_01)[0]
cost_02 = (df.query("date == '2019-04-02'")["ad_cost"].unique() / 1000 * views_02)[0]

views_proc =(views_02 - views_01) / (views_01 / 100)
cliks_proc = (cliks_02 - cliks_01) / (cliks_01 / 100)
ctr_proc = (ctr_02 - ctr_01) / (ctr_01 / 100)
cost_proc = (cost_02 - cost_01) / (cost_01 / 100)

text = f"Отчет по объявлению 121288 за 2 апреля 2019 года:\n Траты:{cost_02} ({cost_proc:.2f}%) \n Показы: {views_02} ({views_proc:.2f}%)\n Клики: {cliks_02} ({cliks_proc:.2f}%)\n CTR: {ctr_02:.2f}% ({ctr_proc:.2f}%)"

TOKEN = "vk1.a.J-ocXZCP4XdfiNTfhhgIUecuL1xkU2OOPrHrWL7sruYJEIfCkR1YxCkrgqdy5RqgwCIcZVfkTLPKFirxwmL--fW5EpsLgPHSRpAJjmvxwmereHGHYv2R9ILWGXlZ8mdzfklheDwu93EUaOFWJfc3xvBaK1OmC5y5TCuj9yGR2MsDiI-n0vxETJwYhPqHm6vcsQ-G_N2cGhV_fFrF8Wk50w"
USER_ID = 812810158  # замените на ваш цифровой ID

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()

vk.messages.send(
    user_id=USER_ID,
    message=text,
    random_id=random.randint(1, 2**31 - 1)
)
