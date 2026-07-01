import math
import random

random.seed(42)

CITIES_DATA = [
    # --- National & Zonal Major Hubs ---
    ("Delhi", 28.6139, 77.2090, "hub"),
    ("Mumbai", 19.0760, 72.8777, "hub"),
    ("Kolkata", 22.5726, 88.3639, "hub"),
    ("Chennai", 13.0827, 80.2707, "hub"),
    ("Bengaluru", 12.9716, 77.5946, "hub"),
    ("Hyderabad", 17.3850, 78.4867, "hub"),
    ("Ahmedabad", 23.0225, 72.5714, "hub"),
    ("Pune", 18.5204, 73.8567, "hub"),
    ("Lucknow", 26.8467, 80.9462, "hub"),
    ("Patna", 25.5941, 85.1376, "hub"),
    ("Guwahati", 26.1445, 91.7362, "hub"),
    ("Bhopal", 23.2599, 77.4126, "hub"),
    ("Jaipur", 26.9124, 75.7873, "hub"),
    ("Bhubaneswar", 20.2961, 85.8245, "hub"),
    ("Nagpur", 21.1458, 79.0882, "hub"),
    ("Itarsi", 22.6139, 77.7564, "hub"),
    ("Jhansi", 25.4484, 78.5685, "hub"),
    ("Ambala", 30.3752, 76.7821, "hub"),
    ("Vijayawada", 16.5062, 80.6480, "hub"),
    ("Visakhapatnam", 17.6868, 83.2185, "hub"),
    
    # --- Andhra Pradesh ---
    ("Tirupati", 13.6288, 79.4192, "medium"),
    ("Guntur", 16.3067, 80.4365, "medium"),
    ("Nellore", 14.4426, 79.9865, "medium"),
    ("Kurnool", 15.8281, 78.0373, "medium"),
    ("Rajahmundry", 17.0005, 81.8040, "medium"),
    ("Kakinada", 16.9891, 82.2475, "small"),
    ("Kadapa", 14.4673, 78.8242, "small"),
    ("Anantapur", 14.6819, 77.6006, "small"),
    ("Eluru", 16.7107, 81.1035, "small"),
    ("Vizianagaram", 18.1162, 83.4034, "small"),
    ("Srikakulam", 18.2969, 83.8938, "small"),
    ("Ongole", 15.5057, 80.0499, "small"),
    ("Chittoor", 13.2172, 79.1003, "small"),
    
    # --- Arunachal Pradesh ---
    ("Itanagar", 27.0844, 93.6053, "small"),
    ("Pasighat", 28.0619, 95.3256, "small"),
    
    # --- Assam ---
    ("Dibrugarh", 27.4728, 94.9120, "medium"),
    ("Silchar", 24.8333, 92.7789, "medium"),
    ("Jorhat", 26.7509, 94.2037, "small"),
    ("Nagaon", 26.3482, 92.6836, "small"),
    ("Tinsukia", 27.4922, 95.3558, "medium"),
    ("Tezpur", 26.6338, 92.7926, "small"),
    ("Bongaigaon", 26.4719, 90.5581, "medium"),
    ("Lumding", 25.7533, 93.1704, "hub"),
    ("Rangiya", 26.4385, 91.6252, "medium"),
    ("Sivasagar", 26.9826, 94.6425, "small"),
    ("North Lakhimpur", 27.2355, 94.0991, "small"),
    
    # --- Bihar ---
    ("Gaya", 24.7955, 84.9994, "hub"),
    ("Bhagalpur", 25.2425, 87.0135, "medium"),
    ("Muzaffarpur", 26.1209, 85.3647, "hub"),
    ("Purnia", 25.7771, 87.4753, "small"),
    ("Darbhanga", 26.1542, 85.8918, "medium"),
    ("Arrah", 25.5647, 84.6687, "medium"),
    ("Begusarai", 25.4182, 86.1274, "small"),
    ("Katihar", 25.5381, 87.5714, "hub"),
    ("Hajipur", 25.6858, 85.2146, "medium"),
    ("Chhapra", 25.7811, 84.7277, "medium"),
    ("Bettiah", 26.8014, 84.5034, "small"),
    ("Motihari", 26.6571, 84.9224, "small"),
    ("Saharsa", 25.8814, 86.6027, "small"),
    ("Sasaram", 24.9546, 84.0169, "medium"),
    ("Buxar", 25.5603, 83.9805, "small"),
    ("Samastipur", 25.8630, 85.7810, "hub"),
    ("Jamalpur", 25.3142, 86.4952, "medium"),
    ("Nawada", 24.8894, 85.5432, "small"),
    ("Siwan", 26.2205, 84.3600, "small"),
    ("Kishanganj", 26.0740, 87.9380, "small"),
    ("Jehanabad", 25.2144, 84.9873, "small"),
    ("Aurangabad Bihar", 24.7539, 84.3750, "small"),
    ("Munger", 25.3748, 86.4735, "small"),
    ("Madhubani", 26.3484, 86.0713, "small"),
    
    # --- Chhattisgarh ---
    ("Raipur", 21.2514, 81.6296, "hub"),
    ("Bilaspur", 22.0790, 82.1399, "hub"),
    ("Durg", 21.1904, 81.2849, "medium"),
    ("Bhilai", 21.1938, 81.3509, "medium"),
    ("Korba", 22.3595, 82.6787, "small"),
    ("Rajnandgaon", 21.0970, 81.0345, "small"),
    ("Jagdalpur", 19.0714, 82.0239, "small"),
    ("Ambikapur", 23.1215, 83.1812, "small"),
    ("Raigarh", 21.8974, 83.3953, "small"),
    ("Dhamtari", 20.7099, 81.5472, "small"),
    
    # --- Goa ---
    ("Panaji", 15.4909, 73.8278, "medium"),
    ("Margao", 15.2736, 73.9582, "medium"),
    ("Vasco da Gama", 15.3995, 73.8115, "small"),
    
    # --- Gujarat ---
    ("Surat", 21.1702, 72.8311, "hub"),
    ("Vadodara", 22.3072, 73.1812, "hub"),
    ("Rajkot", 22.3039, 70.8022, "medium"),
    ("Bhavnagar", 21.7645, 72.1519, "medium"),
    ("Jamnagar", 22.4707, 70.0577, "small"),
    ("Junagadh", 21.5222, 70.4579, "small"),
    ("Gandhinagar", 23.2156, 72.6369, "medium"),
    ("Anand", 22.5645, 72.9289, "small"),
    ("Morbi", 22.8253, 70.8349, "small"),
    ("Bharuch", 21.7051, 72.9959, "small"),
    ("Valsad", 20.5993, 72.9342, "small"),
    ("Navsari", 20.9467, 72.9520, "small"),
    ("Bhuj", 23.2420, 69.6669, "small"),
    ("Porbandar", 21.6417, 69.6093, "small"),
    ("Gandhidham", 23.0762, 70.1338, "small"),
    ("Mehsana", 23.5880, 72.3693, "small"),
    ("Palanpur", 24.1719, 72.4386, "small"),
    ("Godhra", 22.7756, 73.6149, "small"),
    ("Surendranagar", 22.7244, 71.6380, "small"),
    
    # --- Haryana ---
    ("Faridabad", 28.4089, 77.3178, "medium"),
    ("Gurugram", 28.4595, 77.0266, "medium"),
    ("Panipat", 29.3909, 76.9635, "medium"),
    ("Yamunanagar", 30.1290, 77.2674, "small"),
    ("Rohtak", 28.8955, 76.6066, "medium"),
    ("Hisar", 29.1492, 75.7217, "medium"),
    ("Karnal", 29.6857, 76.9905, "small"),
    ("Sonipat", 28.9931, 77.0151, "small"),
    ("Panchkula", 30.6942, 76.8606, "small"),
    ("Sirsa", 29.5312, 75.0318, "small"),
    ("Jind", 29.3138, 76.3133, "small"),
    ("Rewari", 28.1833, 76.6167, "hub"),
    ("Bahadurgarh", 28.6924, 76.9240, "small"),
    ("Palwal", 28.1447, 77.3276, "small"),
    
    # --- Himachal Pradesh ---
    ("Shimla", 31.1048, 77.1734, "medium"),
    ("Dharamshala", 32.2190, 76.3234, "small"),
    ("Solan", 30.9045, 77.0967, "small"),
    ("Mandi", 31.5892, 76.9182, "small"),
    ("Una", 31.4684, 76.2708, "small"),
    ("Hamirpur", 31.6862, 76.5215, "small"),
    
    # --- Jammu & Kashmir ---
    ("Srinagar", 34.0837, 74.7973, "hub"),
    ("Jammu", 32.7266, 74.8570, "hub"),
    ("Anantnag", 33.7311, 75.1487, "small"),
    ("Baramulla", 34.2028, 74.3519, "small"),
    ("Kathua", 32.3878, 75.5244, "small"),
    ("Udhampur", 32.9274, 75.1311, "medium"),
    
    # --- Jharkhand ---
    ("Ranchi", 23.3441, 85.3096, "hub"),
    ("Jamshedpur", 22.8046, 86.2029, "hub"),
    ("Dhanbad", 23.7957, 86.4304, "hub"),
    ("Bokaro", 23.6693, 86.1511, "medium"),
    ("Deoghar", 24.4818, 86.6940, "small"),
    ("Hazaribagh", 23.9925, 85.3637, "small"),
    ("Giridih", 24.1860, 86.3161, "small"),
    ("Ramgarh", 23.6300, 85.5100, "small"),
    ("Sahibganj", 25.1824, 87.6419, "small"),
    ("Medininagar", 24.0324, 84.0700, "small"),
    ("Chaibasa", 22.5630, 85.8080, "small"),
    ("Dumka", 24.2614, 87.2471, "small"),
    
    # --- Karnataka ---
    ("Hubballi", 15.3647, 75.1240, "hub"),
    ("Mysuru", 12.2958, 76.6394, "medium"),
    ("Mangaluru", 12.9141, 74.8560, "medium"),
    ("Belagavi", 15.8497, 74.4977, "medium"),
    ("Davanagere", 14.4644, 75.9218, "small"),
    ("Ballari", 15.1394, 76.9214, "medium"),
    ("Kalaburagi", 17.3297, 76.8343, "medium"),
    ("Tumakuru", 13.3392, 77.1140, "small"),
    ("Shivamogga", 13.9299, 75.5681, "small"),
    ("Raichur", 16.2120, 77.3556, "small"),
    ("Bidar", 17.9104, 77.5199, "small"),
    ("Hospet", 15.2689, 76.3909, "small"),
    ("Hassan", 13.0072, 76.1026, "small"),
    ("Udupi", 13.3409, 74.7421, "small"),
    ("Karwar", 14.8082, 74.1313, "small"),
    ("Vijayapura", 16.8302, 75.7100, "small"),
    ("Mandya", 12.5218, 76.8951, "small"),
    ("Chitradurga", 14.2251, 76.4006, "small"),
    ("Chikmagalur", 13.3161, 75.7720, "small"),
    
    # --- Kerala ---
    ("Thiruvananthapuram", 8.5241, 76.9366, "hub"),
    ("Kochi", 9.9312, 76.2673, "hub"),
    ("Kozhikode", 11.2588, 75.7804, "medium"),
    ("Kollam", 8.8932, 76.6141, "medium"),
    ("Thrissur", 10.5276, 76.2144, "medium"),
    ("Alappuzha", 9.4981, 76.3388, "small"),
    ("Palakkad", 10.7867, 76.6547, "medium"),
    ("Kottayam", 9.5916, 76.5221, "small"),
    ("Kannur", 11.8745, 75.3704, "small"),
    ("Manjeri", 11.1219, 76.1206, "small"),
    ("Thalassery", 11.7493, 75.4894, "small"),
    ("Kasaragod", 12.5103, 74.9852, "small"),
    ("Malappuram", 11.0735, 76.0740, "small"),
    ("Kalpetta", 11.6094, 76.0828, "small"),
    
    # --- Madhya Pradesh ---
    ("Indore", 22.7196, 75.8577, "hub"),
    ("Jabalpur", 23.1815, 79.9864, "hub"),
    ("Gwalior", 26.2183, 78.1828, "hub"),
    ("Ujjain", 23.1760, 75.7885, "medium"),
    ("Sagar", 23.8388, 78.7378, "medium"),
    ("Dewas", 22.9623, 76.0508, "small"),
    ("Satna", 24.5772, 80.8322, "medium"),
    ("Ratlam", 23.3315, 75.0367, "hub"),
    ("Rewa", 24.5362, 81.3037, "small"),
    ("Katni", 23.8343, 80.3894, "medium"),
    ("Singrauli", 24.1994, 82.6645, "small"),
    ("Burhanpur", 21.3121, 76.2289, "small"),
    ("Khandwa", 21.8258, 76.3526, "medium"),
    ("Bhind", 26.5414, 78.7880, "small"),
    ("Chhindwara", 22.0574, 78.9382, "small"),
    ("Guna", 24.6461, 77.3076, "small"),
    ("Shivpuri", 25.4212, 77.6548, "small"),
    ("Vidisha", 23.5231, 77.8081, "small"),
    ("Chhatarpur", 24.9161, 79.5811, "small"),
    ("Damoh", 23.8335, 79.4422, "small"),
    ("Mandsaur", 24.0725, 75.0674, "small"),
    ("Sehore", 23.2032, 77.0844, "small"),
    ("Hoshangabad", 22.7523, 77.7371, "small"),
    
    # --- Maharashtra ---
    ("Thane", 19.2183, 72.9781, "medium"),
    ("Nashik", 19.9975, 73.7898, "medium"),
    ("Aurangabad", 19.8762, 75.3433, "medium"),
    ("Solapur", 17.6599, 75.9064, "medium"),
    ("Amravati", 20.9320, 77.7523, "medium"),
    ("Nanded", 19.1383, 77.3210, "medium"),
    ("Kolhapur", 16.7050, 74.2433, "medium"),
    ("Akola", 20.7002, 77.0082, "small"),
    ("Sangli", 16.8524, 74.5815, "small"),
    ("Jalgaon", 21.0077, 75.5626, "medium"),
    ("Chandrapur", 19.9615, 79.2961, "small"),
    ("Parbhani", 19.2608, 76.7748, "small"),
    ("Jalna", 19.8410, 75.8864, "small"),
    ("Gondia", 21.4598, 80.1950, "medium"),
    ("Wardha", 20.7453, 78.6022, "small"),
    ("Yavatmal", 20.3888, 78.1204, "small"),
    ("Satara", 17.6805, 73.9911, "small"),
    ("Latur", 18.4088, 76.5630, "small"),
    ("Dhule", 20.9042, 74.7749, "small"),
    ("Ahmednagar", 19.0948, 74.7480, "small"),
    ("Ratnagiri", 16.9944, 73.3000, "small"),
    ("Sindhudurg", 16.1172, 73.6880, "small"),
    ("Bhandara", 21.1687, 79.6548, "small"),
    ("Buldhana", 20.5292, 76.1842, "small"),
    ("Washim", 20.1005, 77.1337, "small"),
    ("Hingoli", 19.7214, 77.1407, "small"),
    ("Gadchiroli", 20.1834, 80.0003, "small"),
    
    # --- Manipur ---
    ("Imphal", 24.8170, 93.9368, "small"),
    ("Jiribam", 24.7958, 93.1250, "small"),
    
    # --- Meghalaya ---
    ("Shillong", 25.5788, 91.8831, "small"),
    ("Mendipathar", 25.9180, 90.6410, "small"),
    
    # --- Mizoram ---
    ("Aizawl", 23.7307, 92.7173, "small"),
    ("Lunglei", 22.8864, 92.7412, "small"),
    
    # --- Nagaland ---
    ("Kohima", 25.6751, 94.1086, "small"),
    ("Dimapur", 25.9061, 93.7271, "medium"),
    
    # --- Odisha ---
    ("Cuttack", 20.4625, 85.8830, "hub"),
    ("Rourkela", 22.2604, 84.8536, "medium"),
    ("Berhampur", 19.3150, 84.7941, "medium"),
    ("Sambalpur", 21.4669, 83.9812, "hub"),
    ("Puri", 19.8135, 85.8312, "medium"),
    ("Balasore", 21.4934, 86.9337, "medium"),
    ("Bhadrak", 21.0574, 86.4958, "small"),
    ("Baripada", 21.9320, 86.7300, "small"),
    ("Jharsuguda", 21.8554, 84.0334, "hub"),
    ("Balangir", 20.7181, 83.4839, "small"),
    ("Rayagada", 19.1685, 83.4150, "small"),
    ("Koraput", 18.8140, 82.7117, "small"),
    ("Angul", 20.8444, 85.1017, "small"),
    ("Kendujhar", 21.6373, 85.5841, "small"),
    
    # --- Punjab ---
    ("Ludhiana", 30.9010, 75.8573, "hub"),
    ("Amritsar", 31.6340, 74.8723, "hub"),
    ("Jalandhar", 31.3260, 75.5762, "hub"),
    ("Patiala", 30.3398, 76.3869, "medium"),
    ("Bathinda", 30.2110, 74.9455, "hub"),
    ("SAS Nagar", 30.6942, 76.6835, "small"),
    ("Hoshiarpur", 31.5246, 75.9187, "small"),
    ("Pathankot", 32.2689, 75.6531, "hub"),
    ("Moga", 30.8166, 75.1746, "small"),
    ("Abohar", 30.1472, 74.1950, "small"),
    ("Khanna", 30.7071, 76.2162, "small"),
    ("Phagwara", 31.2240, 75.7725, "small"),
    ("Firozpur", 30.9255, 74.6121, "medium"),
    ("Kapurthala", 31.3810, 75.3837, "small"),
    ("Sangrur", 30.2450, 75.8422, "small"),
    
    # --- Rajasthan ---
    ("Jodhpur", 26.2389, 73.0243, "hub"),
    ("Kota", 25.2138, 75.8648, "hub"),
    ("Bikaner", 28.0229, 73.3119, "medium"),
    ("Ajmer", 26.4498, 74.6393, "medium"),
    ("Udaipur", 24.5854, 73.7125, "medium"),
    ("Bhilwara", 25.3475, 74.6408, "small"),
    ("Alwar", 27.5530, 76.6346, "medium"),
    ("Bharatpur", 27.2183, 77.4930, "small"),
    ("Sikar", 27.6094, 75.1397, "small"),
    ("Sri Ganganagar", 29.9142, 73.8760, "small"),
    ("Hanumangarh", 29.5851, 74.3216, "small"),
    ("Pali", 25.7713, 73.3234, "small"),
    ("Tonk", 26.1601, 75.7891, "small"),
    ("Baran", 25.2163, 76.5113, "small"),
    ("Jaisalmer", 26.9157, 70.9083, "small"),
    ("Barmer", 25.7531, 71.3975, "small"),
    ("Nagaur", 27.1983, 73.7360, "small"),
    ("Sawai Madhopur", 25.9928, 76.3814, "medium"),
    ("Chittorgarh", 24.8887, 74.6269, "small"),
    ("Churu", 28.2900, 74.9600, "small"),
    ("Jhunjhunu", 28.1347, 75.3995, "small"),
    ("Jhalawar", 24.5954, 76.1606, "small"),
    ("Sirohi", 24.8826, 72.8625, "small"),
    ("Bundi", 25.4412, 75.6427, "small"),
    
    # --- Sikkim (Updated to active/border rail hub alternatives) ---
    ("New Jalpaiguri", 26.6834, 88.4419, "small"),
    ("Rampurhat", 24.1652, 87.7845, "small"),
    
    # --- Tamil Nadu ---
    ("Coimbatore", 11.0168, 76.9558, "hub"),
    ("Madurai", 9.9252, 78.1198, "hub"),
    ("Tiruchirappalli", 10.7905, 78.7047, "hub"),
    ("Salem", 11.6643, 78.1460, "medium"),
    ("Tirunelveli", 8.7139, 77.7567, "medium"),
    ("Tiruppur", 11.1085, 77.3411, "medium"),
    ("Erode", 11.3410, 77.7172, "medium"),
    ("Vellore", 12.9165, 79.1325, "medium"),
    ("Thoothukudi", 8.7642, 78.1348, "small"),
    ("Dindigul", 10.3673, 77.9803, "small"),
    ("Thanjavur", 10.7870, 79.1378, "small"),
    ("Ranipet", 12.9271, 79.3328, "small"),
    ("Sivakasi", 9.4532, 77.7940, "small"),
    ("Karur", 10.9601, 78.0766, "small"),
    ("Nagercoil", 8.1833, 77.4119, "small"),
    ("Hosur", 12.7409, 77.8253, "small"),
    ("Cuddalore", 11.7480, 79.7714, "small"),
    ("Kanchipuram", 12.8342, 79.7036, "small"),
    ("Kumbakonam", 10.9617, 79.3881, "small"),
    ("Tiruvannamalai", 12.2282, 79.0667, "small"),
    ("Pollachi", 10.6588, 77.0105, "small"),
    ("Pudukkottai", 10.3797, 78.8242, "small"),
    ("Nagapattinam", 10.7656, 79.8427, "small"),
    ("Ooty", 11.4102, 76.6950, "small"),
    
    # --- Telangana ---
    ("Warangal", 17.9689, 79.5941, "medium"),
    ("Nizamabad", 18.6725, 78.0941, "medium"),
    ("Khammam", 17.2473, 80.1514, "medium"),
    ("Karimnagar", 18.4386, 79.1288, "small"),
    ("Ramagundam", 18.7618, 79.4419, "small"),
    ("Mahbubnagar", 16.7367, 77.9810, "small"),
    ("Nalgonda", 17.0500, 79.2667, "small"),
    ("Adilabad", 19.6641, 78.5320, "small"),
    ("Suryapet", 17.1365, 79.6237, "small"),
    ("Miryalaguda", 16.8718, 79.5630, "small"),
    ("Siddipet", 18.1018, 78.8524, "small"),
    ("Mancherial", 18.8731, 79.4631, "small"),
    ("Kamareddy", 18.3142, 78.3353, "small"),
    ("Kothagudem", 17.5458, 80.6191, "small"),
    
    # --- Tripura ---
    ("Agartala", 23.8315, 91.2868, "medium"),
    ("Dharmanagar", 24.3667, 92.1667, "small"),
    ("Udaipur Tripura", 23.5333, 91.4833, "small"),
    
    # --- Uttar Pradesh ---
    ("Kanpur", 26.4499, 80.3319, "hub"),
    ("Ghaziabad", 28.6692, 77.4538, "medium"),
    ("Agra", 27.1767, 78.0081, "hub"),
    ("Meerut", 28.9845, 77.7064, "medium"),
    ("Varanasi", 25.3176, 82.9739, "hub"),
    ("Prayagraj", 25.4358, 81.8463, "hub"),
    ("Bareilly", 28.3670, 79.4304, "medium"),
    ("Aligarh", 27.8974, 78.0880, "medium"),
    ("Moradabad", 28.8355, 78.7732, "medium"),
    ("Saharanpur", 29.9640, 77.5460, "medium"),
    ("Gorakhpur", 26.7606, 83.3731, "hub"),
    ("Noida", 28.5355, 77.3910, "small"),
    ("Firozabad", 27.1511, 78.3953, "small"),
    ("Muzaffarnagar", 29.4727, 77.7085, "small"),
    ("Mathura", 27.4924, 77.6737, "medium"),
    ("Ayodhya", 26.7922, 82.1998, "medium"),
    ("Mirzapur", 25.1337, 82.5644, "small"),
    ("Rae Bareli", 26.2236, 81.2403, "small"),
    ("Bahraich", 27.5756, 81.5950, "small"),
    ("Sitapur", 27.5683, 80.6787, "small"),
    ("Jaunpur", 25.7464, 82.6837, "small"),
    ("Lakhimpur", 27.9443, 80.7778, "small"),
    ("Hathras", 27.5995, 78.0520, "small"),
    ("Banda", 25.4817, 80.3347, "small"),
    ("Amroha", 28.9044, 78.4673, "small"),
    ("Hardoi", 27.3941, 80.1284, "small"),
    ("Fatehpur", 25.9304, 80.8128, "small"),
    ("Etawah", 26.7782, 79.0233, "small"),
    ("Ballia", 25.7617, 84.1481, "small"),
    ("Ghazipur", 25.5853, 83.5770, "small"),
    ("Gonda", 27.1331, 81.9632, "medium"),
    ("Sultanpur", 26.2648, 82.0727, "small"),
    ("Deoria", 26.5049, 83.7781, "small"),
    ("Azamgarh", 26.0668, 83.1868, "small"),
    ("Basti", 26.7921, 82.7126, "small"),
    ("Mau", 25.9414, 83.5615, "small"),
    ("Farrukhabad", 27.3824, 79.5843, "small"),
    ("Hapur", 28.7306, 77.7759, "small"),
    ("Bulandshahr", 28.4070, 77.8498, "small"),
    ("Rampur", 28.8046, 79.0021, "small"),
    ("Sambhal", 28.5904, 78.5524, "small"),
    ("Lalitpur", 24.6865, 78.4116, "small"),
    ("Orai", 25.9897, 79.4503, "small"),
    
    # --- Uttarakhand ---
    ("Dehradun", 30.3165, 78.0322, "hub"),
    ("Haridwar", 29.9457, 78.1642, "hub"),
    ("Roorkee", 29.8543, 77.8880, "medium"),
    ("Haldwani", 29.2183, 79.5126, "medium"),
    ("Rudrapur", 28.9800, 79.4000, "small"),
    ("Kashipur", 29.2104, 78.9619, "small"),
    ("Rishikesh", 30.0869, 78.2676, "small"),
    ("Pithoragarh", 29.5800, 80.2200, "small"),
    
    # --- West Bengal ---
    ("Asansol", 23.6889, 86.9749, "hub"),
    ("Siliguri", 26.7271, 88.3953, "medium"),
    ("Durgapur", 23.5204, 87.3119, "medium"),
    ("Bardhaman", 23.2324, 87.8615, "medium"),
    ("Malda", 25.0108, 88.1411, "medium"),
    ("Baharampur", 24.0981, 88.2497, "small"),
    ("Habra", 22.8373, 88.6602, "small"),
    ("Kharagpur", 22.3302, 87.3237, "hub"),
    ("Shantipur", 23.2393, 88.5441, "small"),
    ("Dankuni", 22.6840, 88.2936, "small"),
    ("Alipurduar", 26.4916, 89.5252, "small"),
    ("Cooch Behar", 26.3452, 89.4484, "small"),
    ("Purulia", 23.3323, 86.3644, "small"),
    ("Bankura", 23.2324, 87.0632, "small"),
    ("Jalpaiguri", 26.5215, 88.7196, "small"),
    ("Balurghat", 25.2217, 88.7656, "small"),
    ("Haldia", 22.0257, 88.0583, "small"),
    ("Krishnanagar", 23.4003, 88.4942, "small"),
    ("Ranaghat", 23.1729, 88.5615, "small"),
    ("Bolpur", 23.6720, 87.6917, "small"),
    ("Basirhat", 22.6578, 88.8911, "small"),
    
    # --- Other Union Territories & Remote Areas ---
    ("Chandigarh", 30.7333, 76.7794, "medium"),
    ("Daman", 20.4167, 72.8500, "small"),
    ("Silvassa", 20.2666, 73.0166, "small"),
    ("Diu", 20.7144, 70.9822, "small"),
    ("Leh", 34.1526, 77.5771, "small"),
    ("Kargil", 34.5539, 76.1349, "small"),
    ("Puducherry", 11.9416, 79.8083, "medium"),
    ("Karaikal", 10.9254, 79.8380, "small")
]

UNIQUE_CITIES = {}
for name, lat, lon, tier in CITIES_DATA:
    if name not in UNIQUE_CITIES:
        UNIQUE_CITIES[name] = {"lat": lat, "lon": lon, "tier": tier}

CITY_NAMES = list(UNIQUE_CITIES.keys())

def haversine(lat1, lon1, lat2, lon2):
    #Computes the great-circle distance between two points in kilometers
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2) ** 2 + 
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def generate_travel_time(distance_km):
    #Computes train travel time based on 55 km/h with ±12% random variation, rounded to 5 mins
    base_hours = distance_km / 55.0
    base_minutes = base_hours * 60.0
    variation = random.uniform(-0.12, 0.12)
    final_minutes = base_minutes * (1.0 + variation)
    rounded_minutes = max(5, int(round(final_minutes / 5.0) * 5))
    return rounded_minutes

def generate_average_delay():
    #Generates average delays matching the precise percentage distributions requested
    p = random.random()
    if p < 0.05:
        return int(round(random.uniform(0, 5)))
    elif p < 0.35:
        return int(round(random.uniform(5, 15)))
    elif p < 0.62:
        return int(round(random.uniform(15, 30)))
    elif p < 0.95:
        return int(round(random.uniform(30, 60)))
    else:
        return int(round(random.uniform(60, 120)))

def build_network():
    #Constructs a deterministic, fully connected network of 1800-2000 unique undirected edges.
    edges = set()
    adj_count = {name: 0 for name in CITY_NAMES}
    
    # Establish Regional Long Distance Routes Between National Hubs
    primary_hubs = ["Delhi", "Mumbai", "Kolkata", "Chennai", "Bengaluru", "Hyderabad", "Ahmedabad", "Pune", "Patna", "Lucknow", "Guwahati", "Bhopal", "Jaipur"]
    for i in range(len(primary_hubs)):
        u = primary_hubs[i]
        # Calculate distances to all other hubs to find adjacent hub neighbors
        hub_distances = []
        for j in range(len(primary_hubs)):
            if i == j: 
                continue
            v = primary_hubs[j]
            d = haversine(UNIQUE_CITIES[u]["lat"], UNIQUE_CITIES[u]["lon"], UNIQUE_CITIES[v]["lat"], UNIQUE_CITIES[v]["lon"])
            hub_distances.append((d, v))
        hub_distances.sort()
        
        # Only evaluate connections to the 2 closest regional hubs to skip 1-2 stations at max
        for d, v in hub_distances[:2]:
            if primary_hubs.index(u) < primary_hubs.index(v):
                if random.random() < 0.65:
                    edge = (min(u, v), max(u, v))
                    edges.add(edge)
                    adj_count[u] += 1
                    adj_count[v] += 1

    # 2. Distance-Based Closest Cluster Connection phase
    for source in CITY_NAMES:
        src_lat = UNIQUE_CITIES[source]["lat"]
        src_lon = UNIQUE_CITIES[source]["lon"]
        src_tier = UNIQUE_CITIES[source]["tier"]
        
        # Determine local connectivity limit targets based on specified structural density constraints
        if src_tier == "hub":
            target_neighbors = random.randint(8, 12)
        elif src_tier == "medium":
            target_neighbors = random.randint(5, 6)
        else:
            target_neighbors = random.randint(3, 4)
            
        # Calculate Haversine distance mappings sorted progressively by vicinity
        distances = []
        for dest in CITY_NAMES:
            if source == dest:
                continue
            d = haversine(src_lat, src_lon, UNIQUE_CITIES[dest]["lat"], UNIQUE_CITIES[dest]["lon"])
            distances.append((d, dest))
        distances.sort()
        
        # Link immediate neighbors to assure localized clustering topology structure
        added = 0
        for dist, dest in distances:
            if added >= target_neighbors:
                break
            edge = (min(source, dest), max(source, dest))
            if edge not in edges:
                edges.add(edge)
                adj_count[source] += 1
                adj_count[dest] += 1
            added += 1

    # 3. Connectivity Verification and Bridging (BFS Component Check)
    def get_components():
        components = []
        visited = set()
        for city in CITY_NAMES:
            if city not in visited:
                comp = []
                queue = [city]
                visited.add(city)
                while queue:
                    curr = queue.pop(0)
                    comp.append(curr)
                    # Find neighbors in current edge pool
                    for u, v in edges:
                        nxt = None
                        if u == curr: nxt = v
                        elif v == curr: nxt = u
                        if nxt and nxt not in visited:
                            visited.add(nxt)
                            queue.append(nxt)
                components.append(comp)
        return components

    # Connect islands or remote zones (like Port Blair/Leh/Kavaratti) to their closest mainland counterparts
    components = get_components()
    while len(components) > 1:
        main_comp = components[0]
        other_comp = components[1]
        
        # Find the geographically closest pairing to stitch elements cleanly
        best_dist = float('inf')
        best_pair = None
        
        for c1 in main_comp:
            for c2 in other_comp:
                d = haversine(UNIQUE_CITIES[c1]["lat"], UNIQUE_CITIES[c1]["lon"], UNIQUE_CITIES[c2]["lat"], UNIQUE_CITIES[c2]["lon"])
                if d < best_dist:
                    best_dist = d
                    best_pair = (c1, c2)
                    
        if best_pair:
            u, v = best_pair
            edges.add((min(u, v), max(u, v)))
            
        components = get_components()

    # 4. Global Density Expansion Phase to fulfill exact 1800-2000 Undirected Edges Requirement
    TARGET_TOTAL_EDGES = 1915
    all_possible_pairs = []
    for i in range(len(CITY_NAMES)):
        for j in range(i + 1, len(CITY_NAMES)):
            u, v = CITY_NAMES[i], CITY_NAMES[j]
            if (min(u, v), max(u, v)) not in edges:
                d = haversine(UNIQUE_CITIES[u]["lat"], UNIQUE_CITIES[u]["lon"], UNIQUE_CITIES[v]["lat"], UNIQUE_CITIES[v]["lon"])
                all_possible_pairs.append((d, u, v))
                
    # Sort pairs by distance so extra intercity tracks remain realistic and regional
    all_possible_pairs.sort()
    
    for d, u, v in all_possible_pairs:
        if len(edges) >= TARGET_TOTAL_EDGES:
            break
        edges.add((min(u, v), max(u, v)))

    return list(edges)

def main():
    # 1. Output locations.txt
    with open("location.txt", "w", encoding="utf-8") as f:
        for name in CITY_NAMES:
            lat = UNIQUE_CITIES[name]["lat"]
            lon = UNIQUE_CITIES[name]["lon"]
            f.write(f"{name},{lat:.4f},{lon:.4f}\n")

    # Generate edge network configurations
    network_edges = build_network()

    # 3. Output stations.txt
    with open("stations.txt", "w", encoding="utf-8") as f:
        for u, v in network_edges:
            dist = haversine(UNIQUE_CITIES[u]["lat"], UNIQUE_CITIES[u]["lon"], UNIQUE_CITIES[v]["lat"], UNIQUE_CITIES[v]["lon"])
            travel_time = generate_travel_time(dist)
            delay = generate_average_delay()
            f.write(f"{u},{v},{travel_time},{delay}\n")

if __name__ == "__main__":
    main()