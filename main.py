from bakery import assert_equal
from drafter import *
from dataclasses import dataclass

hide_debug_information()
set_website_title("Your Drafter Website")
set_website_framed(False)
set_website_style("7")

@dataclass
class Structure:
    structure_name:str
    primary_antibody:str
    primary_ratio:int
    staining_molecule:str
    ratio:int
    
@dataclass
class State:
    treatment_groups:int
    data_points:int
    goal:str
    stain_molecules: list[Structure]
    
nucleus= Structure("Nucleus","pass",0,"Hoechst",500)
f_actin= Structure("F-actin","pass",0,"Rhodamine Phalloidin",50)
g_actin= Structure("G-actin","pass",0,"AlexaFluor488",200)
yap_taz= Structure("YAP/TAZ","Primary YAP/TAZ antibody",200,"AlexaFluor488",500)
trop= Structure("Tropomyosin 3.1","Primary Tropomyosin 3.1 antibody",100,"Alexa FluorTM 488",100)

def drop_n_stain (dishes:int) -> str:
    """Takes in the total number of dishes that the user will need to stain and returns how much Drop-n-Stain they should buy"""
    if dishes<=50:
        return "1 2mL bottle"
    elif dishes>50 and dishes<=100:
        return "2 2mL bottles"
    elif dishes>100 and dishes<=280:
        return "1 10mL bottle"
    elif dishes>280 and dishes<=330:
        return "1 10mL bottle and 1 2mL bottle"
    elif dishes>330 and dishes<=560:
        return "2 10mL bottles"
    elif dishes>560 and dishes<=840:
        return "3 10mL bottles"
    elif dishes>840:
        return "Industrial supply of"

assert_equal(drop_n_stain(0),"1 2mL bottle")
assert_equal(drop_n_stain(50),"1 2mL bottle")
assert_equal(drop_n_stain(100),"2 2mL bottles")
assert_equal(drop_n_stain(280),"1 10mL bottle")
assert_equal(drop_n_stain(330),"1 10mL bottle and 1 2mL bottle")
assert_equal(drop_n_stain(560),"2 10mL bottles")
assert_equal(drop_n_stain(840),"3 10mL bottles")
assert_equal(drop_n_stain(10000),"Industrial supply of")

def materials_primary_anti (stain_name:str,ratio:int,dishes_per_batch:int,batches:int)->str:
    """Takes in the name of the primary antibody, the necessary ratio of that antibody to Permablock, the number of dishes needed per batch, and the total number of batches for the experiment.
    Returns a string for the materials list that indicates what stain is needed and how much."""
    if stain_name=="pass":
        return "\n"
    elif stain_name!="pass":
        functional_dishes_pb=dishes_per_batch+1+(dishes_per_batch//4)
        functional_dishes_tot=functional_dishes_pb*batches
        amount_primary= functional_dishes_tot
        amount_pb=functional_dishes_tot*ratio
        return "\n"+"         - "+str(amount_primary)+"uL "+stain_name+"\n"
    
assert_equal(materials_primary_anti("pass",0,6,3),"\n")
assert_equal(materials_primary_anti("Primary YAP/TAZ antibody",200,6,3),"\n         - 24uL Primary YAP/TAZ antibody\n")
assert_equal(materials_primary_anti("Primary Tropomyosin 3.1 antibody",100,15,5),"\n         - 95uL Primary Tropomyosin 3.1 antibody\n")

def procedures_primary_anti (stain_name:str,ratio:int)->str:
    """Takes in the name of the primary antibody and the necessary ratio of that antibody to Permablock.
    Returns a string of either 0 or 2 steps for the procedures that details how to do the primary staining with the user's stain and expected ratio."""
    if stain_name=="pass":
        return "         2. Make"
    elif stain_name!="pass":
        return """         2. Stain the chondrocytes with 200uL of primary antibody solution containing Permblock and a 1:"""+str(ratio)+""" ratio of """+stain_name+""".
         3. Refrigerate the cells at 4 ℃ overnight.
         4. In the morning, make"""

assert_equal(procedures_primary_anti("pass",0),"         2. Make")
assert_equal(procedures_primary_anti("Primary YAP/TAZ antibody",200),"""         2. Stain the chondrocytes with 200uL of primary antibody solution containing Permblock and a 1:200 ratio of Primary YAP/TAZ antibody.
         3. Refrigerate the cells at 4 ℃ overnight.
         4. In the morning, make""")
assert_equal(procedures_primary_anti("Primary Tropomyosin 3.1 antibody",100),"""         2. Stain the chondrocytes with 200uL of primary antibody solution containing Permblock and a 1:100 ratio of Primary Tropomyosin 3.1 antibody.
         3. Refrigerate the cells at 4 ℃ overnight.
         4. In the morning, make""")
        
def quant_2_statement (goal:str,molecule:str)->str:
    """Takes in the goal of the users experiment and the third molecule in their list of Structue dataclasses.
    Returns a string describing a step of the quantitative data analysis that explains how to use FIJI."""
    if goal== "Find the percentage of a molecule that is in the nucleus":
        return "Use FIJI to find the integrated density of "+molecule+" fluorescence in the nucleus vs. the cytoplasm"
    elif goal== "Find the ratio of G-actin to F-actin in the cell":
        return "Use FIJI to find the integrated density of "+molecule+" fluorescence compared to the integrated density of F-actin fluorescence"
    
assert_equal(quant_2_statement("different goal","different molecule"),None)
assert_equal(quant_2_statement("Find the percentage of a molecule that is in the nucleus","YAP/TAZ"),"Use FIJI to find the integrated density of YAP/TAZ fluorescence in the nucleus vs. the cytoplasm")
assert_equal(quant_2_statement("Find the ratio of G-actin to F-actin in the cell","G-actin"),"Use FIJI to find the integrated density of G-actin fluorescence compared to the integrated density of F-actin fluorescence")

def quant_4_statement (goal:str)->str:
    """Takes in the goal of the users experiment and returns a string describing a step of the quantitative data analysis that explains what to do with the integrated density values they receive."""
    if goal== "Find the percentage of a molecule that is in the nucleus":
        return "nuclear/cytoplasmic integrated densities"
    elif goal== "Find the ratio of G-actin to F-actin in the cell":
        return "G-actin/F-actin integrated densities"
    
assert_equal(quant_4_statement("different goal"),None)
assert_equal(quant_4_statement("Find the percentage of a molecule that is in the nucleus"),"nuclear/cytoplasmic integrated densities")
assert_equal(quant_4_statement("Find the ratio of G-actin to F-actin in the cell"),"G-actin/F-actin integrated densities")
    
def add_2 (number:int,goal:str)->str:
    """Takes in the goal of the user's experiment and a number. Returns 2 plus that number or just that number depending on the goal of the eperiment."""
    if goal== "Find the percentage of a molecule that is in the nucleus":
        return str(number+2)
    elif goal== "Find the ratio of G-actin to F-actin in the cell":
        return str(number)
    
assert_equal(add_2(4,"different goal"),None)
assert_equal(add_2(-5,"Find the percentage of a molecule that is in the nucleus"),"-3")
assert_equal(add_2(0,"Find the percentage of a molecule that is in the nucleus"),"2")
assert_equal(add_2(4,"Find the ratio of G-actin to F-actin in the cell"),"4")

    
def materials_2nd_stains (structures:list[Structure],dishes_per_batch:int,groups:int,batches:int)->str:
    """Takes in the full list of the Structure instances for the molecules that the user needs to stain for, the number of dishes needed per batch, and the total number of batches for the experiment.
    Returns a string for the materials list that indicates what stain is needed and how much."""
    string=""
    for structure in structures:
        stain_dishes=dishes_per_batch-groups
        #This returns negative numbers if the treatment groups to data points ratio is too high
        functional_dishes_pb=stain_dishes+1+(stain_dishes//4)
        functional_dishes_tot=functional_dishes_pb*batches
        amount_secondary= functional_dishes_tot
        amount_pb=functional_dishes_tot*structure.ratio
        string+="         - "+str(amount_secondary)+"uL "+structure.staining_molecule+"\n"
    return string

assert_equal(materials_2nd_stains([Structure("Nucleus","pass",0,"Hoechst",500),
                                   Structure("F-actin","pass",0,"Rhodamine Phalloidin",50),
                                   Structure("G-actin","pass",0,"AlexaFluor488",200)],8,4,3),
             "         - 18uL Hoechst\n         - 18uL Rhodamine Phalloidin\n         - 18uL AlexaFluor488\n")

@route
def index(state: State) -> Page:
    """Takes in the state dataclass and returns a page with the title of the website and a button to start"""
    return Page(state, [
        large_font("Immunofluorescence Friend\n"),
        "Press the button to start!\n",
        Button("BEGIN","start")
    ])

@route
def start(state:State)-> Page:
    """Takes in the state dataclass and returns a page with two textboxes and a selectbox for user inputs. Includes a back button and a next button."""
    return Page(state, [
        "Please enter the number of treatment groups that you plan to have (including control):\n",
        TextBox("user_groups",state.treatment_groups),
        "\n",
        "Please enter the number of data points that you would like for each treatment group:\n",
        TextBox("user_points",state.data_points),
        "\n",
        "Please select the goal of your experiment:" + "\n",
        SelectBox("user_goal",
                  ["Find the percentage of a molecule that is in the nucleus","Find the ratio of G-actin to F-actin in the cell"],
                  state.goal),
        #edit the list above to contain more options, more accurate, etc.
        "\n",
        Button("BACK","home"),
        Button("NEXT","next_to_second_inputs")
    ])

@route
def next_to_second_inputs(state:State,user_groups:str,user_points:str,user_goal:str)-> Page:
    """Takes in the state dataclass and the number of treatment groups, the number of data points per group, and the goal that the user input.
    Adds the user input values to the appropriate state fields.
    Returns either a page with checkboxes for molecules or sends the user directly to the results page."""
    state.treatment_groups=int(user_groups)
    state.data_points=int(user_points)
    state.goal=user_goal
    if state.stain_molecules==[]:
        state.stain_molecules.append(nucleus)
        state.stain_molecules.append(f_actin)
    if state.goal=="Find the percentage of a molecule that is in the nucleus":
        return Page(state, [
            "Please select the molecule that you would like to stain for (please only select one molecule):\n",
            CheckBox("check_yap_taz"),
            "YAP/TAZ\n",
            CheckBox("check_trop"),
            "Tropomyosin 3.1\n",
            Button("BACK","back_to_first_inputs"),
            Button("HOME","home"),
            Button("NEXT","next_to_results")
        ])
    elif state.goal=="Find the ratio of G-actin to F-actin in the cell":
        state.stain_molecules.append(g_actin)
        return next_to_results(state,False,False)

@route
def next_to_results(state:State,check_yap_taz:bool,check_trop:bool)-> Page:
    """Takes in the state dataclass and boolean values indicating which molecules, if any, were checked on the previous page.
    Adds the additional molecules to state and performs calculations with the integer values in state.
    Returns a page with a string describing the materials and procedures needed for the experiment, incorporating values in state by calling helper functions."""
    #add checked molecules to state.stain_molecules
    if check_yap_taz:
        state.stain_molecules.append(yap_taz)
    if check_trop:
        state.stain_molecules.append(trop)
    #calculate quantities based on user goals for number of treatment groups and number of data points per group
    groups=state.treatment_groups
    points_per_group=state.data_points
    total_points=groups*points_per_group
    images_per_group=(points_per_group+4)//5
    images_per_dish=3
    dishes_per_group=images_per_group//images_per_dish
    dishes_needed=dishes_per_group*groups
    batches=3
    dishes_per_batch=(dishes_needed+2)//3
    return Page(state, [
        """
        Materials:
        
         - Extracted chondrocytes seeded and treated per your experiment on a total of """+str(dishes_needed)+""" glass slides, prepared in """+str(batches)+""" batches ("""+str(dishes_per_batch)+""" dishes needed per batch)
         - """ +str(dishes_needed)+ """ individual glass dishes"""+materials_primary_anti(state.stain_molecules[2].primary_antibody, state.stain_molecules[2].primary_ratio, dishes_per_batch, batches)+
"""         - Refrigerator with controlled temperature down to 4 ℃
"""+materials_2nd_stains(state.stain_molecules,dishes_per_batch,groups,batches)+
"""         - 1 100mL bottle permeabilization/blocking buffer (PBS), or more as needed (Thermo Fisher Scientific SuperBlock (PBS) Blocking Buffer recommended)
         - Aluminum foil container big enough to hold """+str(dishes_per_group)+""" dishes of cells
         - """+drop_n_stain(dishes_needed)+""" Drop-n-Stain
         - """+str(dishes_needed)+""" glass slides (1 per dish)
         - Confocal microscope ((LSM880) Airyscan Confocal Microscope recommended)
         - Computer that works with confocal microscope


        Procedure:

        Primary and Secondary Staining
         1. Wash seeded and treated chondrocytes with PBS and treat with Permblock for 15 minutes.\n"""+procedures_primary_anti(state.stain_molecules[2].primary_antibody,state.stain_molecules[2].primary_ratio)+
""" your secondary staining solution. Add Permblock and your secondary staining molecules at the proper ratios. For your experiment, this includes a 1:"""+str(state.stain_molecules[0].ratio)+""" ratio of """+state.stain_molecules[0].staining_molecule+""" to stain the """+state.stain_molecules[0].structure_name+
        """, a 1:"""+str(state.stain_molecules[1].ratio)+""" ratio of """+state.stain_molecules[1].staining_molecule+""" to stain the """+state.stain_molecules[1].structure_name+""", and a 1:"""+str(state.stain_molecules[2].ratio)+""" ratio of """+state.stain_molecules[2].staining_molecule+""" to stain the """+state.stain_molecules[2].structure_name+""".
         """+add_2(3,state.goal)+""". Wash the cells with PBS, and treat them with 200uL of the secondary staining solution that you made in step 4. If use of primary antibodies is indicated above, make sure to treat one dish with secondary stains but no primary antibodies. This allows you to identify non-specific binding. 
         """+add_2(4,state.goal)+""". Place the chondrocytes in a dark foil container for 1 hour at room temperature.
         """+add_2(5,state.goal)+""". Wash the chondrocytes with PBS 6 times. 
         """+add_2(6,state.goal)+""". Cover the cells on each dish with 1 drop of Drop-n-Stain and a glass slide.
         """+add_2(7,state.goal)+""". Refrigerate the cells in the dark at 4 ℃ until imaging.
         """+add_2(8,state.goal)+""". Repeat steps 1-"""+add_2(7,state.goal)+""" with """+str(batches-1)+""" more rounds of cells. It is recommended to perform the confocal microscopy (procedure below) for each batch of cells before staining the next batch of cells.

        Confocal Microscopy (Imaging)
         1. Make sure your confocal microscope and computer are turned on and calibrated. 
         2. Change the settings to take images of the cells at a 63× objective with a 1024 × 1024 pixel size
         3. Take 3 images from varying locations in each dish.
         4. Repeat steps 1-3 with the cells from each of your stain batches as you prepare them.

        Data Analysis
            Qualitative analysis:
             1. Choose 1 high-quality image from each treatment group (including the control) that visually represents the entire group.
             2. Display and describe the representative images next to each other to visually demonstrate the changes that have or have not occurred in molecule concentration or location.
            Quantitative analysis:
             1. Download the data analysis program FIJI.
             2. """+quant_2_statement(state.goal,state.stain_molecules[2].structure_name)+""". 
             3. In a spreadsheet program, normalize your fluorescence values to the average of the control values.
             4. Using a graphing program (Prism or JMP recommended), create a graph (One-Way ANOVA recommended) comparing your treatment groups (on the x-axis) to their corresponding normalized values of """+quant_4_statement(state.goal)+""".
        """,
        "\n",
        Button("BACK","back_to_second_inputs"),
        Button("HOME","home"),
        Button("FINISH","next_to_finish")
    ])

@route
def next_to_finish(state:State)-> Page:
    """Takes in the state dataclass and returns a page with an encouraging note and buttons to either go back to the results or restart the input process"""
    return Page(state, [
        large_font("Good luck on your experiment!\n"),
        Button("RESTART","restart"),
        "\n",
        Button("BACK","back_to_results"),
    ])

@route
def home(state:State)-> Page:
    """Takes in the state dataclass and returns the very first page of the website (index)"""
    state.stain_molecules=[]
    return index(state)

@route
def restart(state:State) -> Page:
    """Takes in the state dataclass, resets state, and returns the very first page of the website (index)"""
    state.treatment_groups=0
    state.data_points=0
    state.goal=""
    state.stain_molecules=[]
    return index(state)
    
@route
def back_to_first_inputs(state:State)-> Page:
    """Takes in the state dataclass and returns the second page of the website with the first user inputs"""
    return start(state)

@route
def back_to_second_inputs(state:State)-> Page:
    """Takes in the state dataclass and returns a different page of the website depending on the goal in state.
    One page takes you back to the first page of user inputs, and the other page takes you back to the second page of user inputs."""
    user_groups=state.treatment_groups
    user_points=state.data_points
    user_goal=state.goal
    state.stain_molecules=[]
    if state.goal=="Find the percentage of a molecule that is in the nucleus":
        return next_to_second_inputs(state,user_groups,user_points,user_goal)
    elif state.goal=="Find the ratio of G-actin to F-actin in the cell":
        return start(state)

@route
def back_to_results(state:State)-> Page:
    """Takes in the state dataclass, resets the true/false values for the molecules checkboxes, and returns the results page."""
    user_goal=state.goal
    check_nucleus=False
    check_f_actin=False
    check_g_actin=False
    check_yap_taz=False
    check_trop=False
    for molecule in state.stain_molecules:
        if molecule==nucleus:
            check_nucleus=True
        elif molecule==f_actin:
            check_f_actin=True
        elif molecule==g_actin:
            check_g_actin=True
        elif molecule==yap_taz:
            check_yap_taz=True
        elif molecule==trop:
            check_trop==True
    return next_to_results(state,check_yap_taz,check_trop)

start_server(State(0,0,"",[]))
