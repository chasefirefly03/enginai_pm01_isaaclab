import isaaclab.sim as sim_utils
from isaaclab.actuators import ActuatorNetMLPCfg, DCMotorCfg, ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg


PM01_CFG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        usd_path="/home/alny/pm01/urdf/pm01/urdf/pm01/pm01.usd",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=False, solver_position_iteration_count=4, solver_velocity_iteration_count=4
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 1.05),
        joint_pos={
            "j00_hip_pitch_l": -0.24,
            "j01_hip_roll_l": 0.0,
            "j02_hip_yaw_l": 0.0,
            "j03_knee_pitch_l": 0.48,
            "j04_ankle_pitch_l": -0.24,
            "j05_ankle_roll_l": 0.0,
            "j06_hip_pitch_r": -0.24,
            "j07_hip_roll_r": 0.0,
            "j08_hip_yaw_r": 0.0,
            "j09_knee_pitch_r": 0.48,
            "j10_ankle_pitch_r": -0.24,
            "j11_ankle_roll_r": 0.0,
        },
        joint_vel={".*": 0.0},
    ),
    soft_joint_pos_limit_factor=1.0,
    actuators={
        "robot":ImplicitActuatorCfg(
            joint_names_expr = [
                "j00_hip_pitch_l", "j01_hip_roll_l", "j02_hip_yaw_l", 
                "j03_knee_pitch_l", "j04_ankle_pitch_l", "j05_ankle_roll_l",
                "j06_hip_pitch_r", "j07_hip_roll_r", "j08_hip_yaw_r", 
                "j09_knee_pitch_r", "j10_ankle_pitch_r", "j11_ankle_roll_r"
            ],
            effort_limit_sim=300,
            stiffness={
                "j00_hip_pitch_l": 70,
                "j01_hip_roll_l": 50,
                "j02_hip_yaw_l": 50,
                "j03_knee_pitch_l": 70,
                "j04_ankle_pitch_l": 20,
                "j05_ankle_roll_l": 20,
                "j06_hip_pitch_r": 70, 
                "j07_hip_roll_r": 50,
                "j08_hip_yaw_r": 50,
                "j09_knee_pitch_r": 70,
                "j10_ankle_pitch_r": 20,
                "j11_ankle_roll_r": 20, 
            },
            damping={
                "j00_hip_pitch_l": 7.0,   
                "j01_hip_roll_l": 5.0,    
                "j02_hip_yaw_l": 5.0,     
                "j03_knee_pitch_l": 7.0,  
                "j04_ankle_pitch_l": 0.2, 
                "j05_ankle_roll_l": 0.2,                
                "j06_hip_pitch_r": 7.0,   
                "j07_hip_roll_r": 5.0,    
                "j08_hip_yaw_r": 5.0,     
                "j09_knee_pitch_r": 7.0,  
                "j10_ankle_pitch_r": 0.2, 
                "j11_ankle_roll_r": 0.2,  
            },
        ),

    },
)