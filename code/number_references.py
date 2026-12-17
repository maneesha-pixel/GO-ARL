import re, sys

R = {
"murtaza": "M. Murtaza, Y. Ahmed, J.A. Shamsi, F. Sherwani, M. Usman, AI-based personalized e-learning systems: Issues, challenges, and solutions, IEEE Access 10 (2022) 81323–81342.",
"ricci": "F. Ricci, L. Rokach, B. Shapira (Eds.), Recommender Systems Handbook, 2nd ed., Springer, New York, 2015.",
"romero": "C. Romero, S. Ventura, Educational data mining: A review of the state of the art, IEEE Trans. Syst. Man Cybern. Part C Appl. Rev. 40 (6) (2010) 601–618.",
"corbett": "A.T. Corbett, J.R. Anderson, Knowledge tracing: Modeling the acquisition of procedural knowledge, User Model. User-Adapt. Interact. 4 (4) (1995) 253–278.",
"piech": "C. Piech, J. Bassen, J. Huang, S. Ganguli, M. Sahami, L.J. Guibas, J. Sohl-Dickstein, Deep knowledge tracing, in: Adv. Neural Inf. Process. Syst. 28, 2015, pp. 505–513.",
"abdel": "G. Abdelrahman, Q. Wang, B. Nunes, Knowledge tracing: A survey, ACM Comput. Surv. 55 (11) (2023) 224.",
"sutton": "R.S. Sutton, A.G. Barto, Reinforcement Learning: An Introduction, 2nd ed., MIT Press, Cambridge, MA, 2018.",
"liu2019": "Q. Liu, S. Tong, C. Liu, H. Zhao, E. Chen, H. Ma, S. Wang, Exploiting cognitive structure for adaptive learning, in: Proc. 25th ACM SIGKDD Int. Conf. Knowl. Discov. Data Min., 2019, pp. 627–635. https://doi.org/10.1145/3292500.3330922.",
"cai": "D. Cai, Y. Zhang, B. Dai, Learning path recommendation based on knowledge tracing model and reinforcement learning, in: Proc. IEEE 5th Int. Conf. Comput. Commun. (ICCC), 2019, pp. 1881–1885.",
"yun": "Y. Yun, H. Dai, R. An, Y. Zhang, X. Shang, Doubly constrained offline reinforcement learning for learning path recommendation, Knowl.-Based Syst. 284 (2024) 111242. https://doi.org/10.1016/j.knosys.2023.111242.",
"zhang": "F. Zhang, X. Feng, Y. Wang, Personalized process-type learning path recommendation based on process mining and deep knowledge tracing, Knowl.-Based Syst. 303 (2024) 112431. https://doi.org/10.1016/j.knosys.2024.112431.",
"fu": "Z. Fu, Integrating reinforcement learning with dynamic knowledge tracing for personalized learning path optimization, Sci. Rep. 15 (2025) 40202. https://doi.org/10.1038/s41598-025-23900-4.",
"zhou": "L.-Y. Zhou, Y.-Y. Wang, Simulation of personalized English learning path recommendation system based on knowledge graph and deep reinforcement learning, Sci. Rep. 15 (2025) 34554. https://doi.org/10.1038/s41598-025-17918-x.",
"li2026": "Z. Li, M. Xie, Y. Zeng, Q. Lei, R. Li, RHCR: A reinforced heterogeneous knowledge graph for course recommendation, Sci. Rep. 16 (2026) 26838. https://doi.org/10.1038/s41598-026-56490-w.",
"zhao2026": "J. Zhao, J. Kuang, S. Deng, R. Kuang, Z. Zhang, Personalized learning path recommendation for middle school students based on joint optimization of deep reinforcement learning and knowledge tracing, Sci. Rep. 16 (2026) 30209. https://doi.org/10.1038/s41598-026-61166-6.",
"agrawal": "R. Agrawal, R. Srikant, Fast algorithms for mining association rules, in: Proc. 20th Int. Conf. Very Large Data Bases, 1994, pp. 487–499.",
"lee": "Y. Lee, J. Cho, An intelligent course recommendation system, Smart Comput. Rev. 1 (1) (2011) 69–84.",
"shen": "S. Shen, Q. Liu, Z. Huang, Y. Zheng, M. Yin, M. Wang, E. Chen, A survey of knowledge tracing: Models, variants, and applications, IEEE Trans. Learn. Technol. 17 (2024) 1858–1879.",
"doroudi": "S. Doroudi, V. Aleven, E. Brunskill, Where's the reward? A review of reinforcement learning for instructional sequencing, Int. J. Artif. Intell. Educ. 29 (4) (2019) 568–620.",
"wang2023": "J. Wang, Y. Zhang, L. Sun, Y. Liu, W. Zhang, Y. Zhang, Learning path design on knowledge graph by using reinforcement learning, in: Proc. IEEE Int. Conf. Bioinform. Biomed. (BIBM), 2023.",
"hogan": "A. Hogan, E. Blomqvist, M. Cochez, C. d'Amato, G. de Melo, C. Gutierrez, et al., Knowledge graphs, ACM Comput. Surv. 54 (4) (2021) 71.",
"huang": "S. Huang, S. Ontañón, A closer look at invalid action masking in policy gradient algorithms, in: Proc. 35th Int. FLAIRS Conf., 2022.",
"watkins": "C.J.C.H. Watkins, P. Dayan, Q-learning, Mach. Learn. 8 (1992) 279–292.",
"blondel": "V.D. Blondel, J.-L. Guillaume, R. Lambiotte, E. Lefebvre, Fast unfolding of communities in large networks, J. Stat. Mech. Theory Exp. (2008) P10008.",
"networkx": "A.A. Hagberg, D.A. Schult, P.J. Swart, Exploring network structure, dynamics, and function using NetworkX, in: Proc. 7th Python Sci. Conf. (SciPy 2008), 2008, pp. 11–15.",
"matplotlib": "J.D. Hunter, Matplotlib: A 2D graphics environment, Comput. Sci. Eng. 9 (3) (2007) 90–95.",
"demsar": "J. Demšar, Statistical comparisons of classifiers over multiple data sets, J. Mach. Learn. Res. 7 (2006) 1–30.",
"agarwal": "R. Agarwal, M. Schwarzer, P.S. Castro, A.C. Courville, M.G. Bellemare, Deep reinforcement learning at the edge of the statistical precipice, in: Adv. Neural Inf. Process. Syst. 34, 2021, pp. 29304–29320.",
"kuzilek": "J. Kuzilek, M. Hlosta, Z. Zdrahal, Open University Learning Analytics dataset, Sci. Data 4 (2017) 170171. https://doi.org/10.1038/sdata.2017.171.",
"yu": "J. Yu, Y. Wang, Q. Zhong, G. Luo, Y. Mao, K. Sun, W. Feng, W. Xu, S. Cao, K. Zeng, et al., MOOCCubeX: A large knowledge-centered repository for adaptive learning in MOOCs, in: Proc. 30th ACM Int. Conf. Inf. Knowl. Manag. (CIKM), 2021, pp. 4643–4652. https://doi.org/10.1145/3459637.3482010.",
"choi": "Y. Choi, Y. Lee, D. Shin, J. Cho, S. Park, S. Lee, et al., EdNet: A large-scale hierarchical dataset in education, in: Artificial Intelligence in Education (AIED 2020), Lect. Notes Comput. Sci., vol. 12164, Springer, Cham, 2020, pp. 69–73. https://doi.org/10.1007/978-3-030-52240-7_13.",
"junyi": "[dataset] Junyi Academy Foundation, Junyi Academy online learning activity dataset, Kaggle, 2019. https://www.kaggle.com/datasets/junyiacademy/learning-activity-public-dataset-by-junyi-academy.",
"feng": "M. Feng, N.T. Heffernan, K.R. Koedinger, Addressing the assessment challenge with an online system that tutors as it assesses, User Model. User-Adapt. Interact. 19 (3) (2009) 243–266.",
"kumar": "A. Kumar, A. Zhou, G. Tucker, S. Levine, Conservative Q-learning for offline reinforcement learning, in: Adv. Neural Inf. Process. Syst. 33, 2020, pp. 1179–1191.",
"levine": "S. Levine, A. Kumar, G. Tucker, J. Fu, Offline reinforcement learning: Tutorial, review, and perspectives on open problems, arXiv preprint arXiv:2005.01643, 2020.",
}

s = open(sys.argv[1]).read()
order = []
for grp in re.findall(r"\[(@[^\]]+)\]", s):
    for k in re.findall(r"@([A-Za-z0-9]+)", grp):
        if k not in order:
            order.append(k)
num = {k: i + 1 for i, k in enumerate(order)}
missing = [k for k in order if k not in R]
assert not missing, missing


def fmt(nums):
    nums = sorted(set(nums)); out = []; i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if j == i else (f"{nums[i]},{nums[j]}" if j == i + 1 else f"{nums[i]}–{nums[j]}"))
        i = j + 1
    return "\\[" + ",".join(out) + "\\]"


s = re.sub(r"\[(@[^\]]+)\]", lambda m: fmt([num[k] for k in re.findall(r"@([A-Za-z0-9]+)", m.group(1))]), s)
s += "\n" + "\n".join(f"::: {{custom-style=\"Reference\"}}\n\\[{num[k]}\\] {R[k]}\n:::\n" for k in order)
open(sys.argv[2], "w").write(s)
print(len(order), "references; unused:", [k for k in R if k not in num])
