---
type: article
title: "Universal Brain Model: one foundation model for EEG, MEG, iEEG, fMRI, fNIRS"
source: https://github.com/facebookresearch/universal-brain
author: Meta AI / facebookresearch
date: 2026-12-10
collected: 2026-12-10
sha256: fd631610125b5d3289eba4b67b9f1bf990b70ecc72a2a69ec424ae11543aece8
---

Universal Brain Model 
 One foundation model for EEG, MEG, iEEG, fMRI and fNIRS 

 One model for every device: recordings of the human brain from EEG, MEG, iEEG, fMRI and fNIRS (pretraining hours per device) are cut into tokens that one model reads, then adapted to the 74 tasks of NeuralBench, grouped by domain. Benchmark: mean over each device's tasks of each model's score relative to the best model of the task, Universal Brain Model (black) against every other model (colour), and its rank. 
 Demo · Paper · Weights 
 Tutorials · Installation · Quickstart · NeuralBench · Pretraining · Citation 

 Highlights 

 One model, five devices: EEG, MEG, intracranial EEG, fMRI and fNIRS, each read through its own input layer. 
 Pretrained on 113k hours of recordings, by reconstructing masked brain signals and predicting the stimuli (text, speech, images, video). 
 First on every device of NeuralBench (74 tasks, 60 models), with a performance that scales with model size and compute. 

 Model 

 Model 
 Encoder 
 # Parameters 
 # Parameters + Input Proj 

 🤗 universal-brain-xtiny 
 6 layers, width 128 
 1.6M 
 46M 

 🤗 universal-brain-tiny 
 12 layers, width 192 
 5.3M 
 50M 

 🤗 universal-brain-small 
 12 layers, width 384 
 21M 
 66M 

 🤗 universal-brain-base 
 12 layers, width 768 
 85M 
 130M 

 universal-brain-large (coming soon) 
 24 layers, width 1024 
 308M 
 354M 

 Note: the released checkpoints (v0.1) were trained on a subset of the pretraining studies. Updated checkpoints and the large model are coming soon. 

 Tutorials 
 Notebooks that run on a CPU in a few minutes, with Universal Brain Model Tiny: 

 Notebook 
 Task 
 Data 

 eeg_meg_decoding.ipynb 
 which of 4 stimuli (tones, checkerboards; left, right) from 1 s of MEG, then of EEG 
 MNE sample (1.6 GB) 

 ieeg_decoding.ipynb 
 the grip force of the left hand, from each second of ECoG 
 Merk et al., 2022 , one patient (33 MB) 

 fnirs_decoding.ipynb 
 whether each participant is a younger (18-35) or an older (69+) adult, from 30 s of fNIRS, by a model trained on other dyads 
 InterGenSynchrony , 31 dyads (170 MB) 

 fmri_decoding.ipynb 
 whether each image shows an animal, from 4 s of fMRI 
 NOD , one participant's 6 runs (560 MB) 

 fmri_volumetric.ipynb 
 child or adult, from the first seconds of fMRI volumes in MNI space, projected onto fs_LR with Connectome Workbench 
 nilearn's development dataset , 66 participants (400 MB) 

 Installation 
 pip install universal-brain 
 Python 3.12 or later; this installs the neuroai packages 0.5.0, and the weights download from the Hugging Face Hub on first use, with no login.
To change the code: pip install -e ".[dev]" in a clone, then pytest universal_brain . 
 Embed brain recordings 
 import mne 
 import torch 

 from universal_brain import load_encoder , load_processor 

 path = mne . datasets . sample . data_path () / "MEG" / "sample" / "sample_audvis_raw.fif" 
 processor = load_processor ( "base" , device = "eeg" )
 encoder = load_encoder ( "base" , device = "eeg" )

 inputs = processor ( path , starts = [ 0 , 8 , 16 ], duration = 8 ) # three 8-s windows 
 with torch . no_grad ():
 tokens = encoder ( ** inputs ) # (3 windows, 60 channels x 16 patches, 768) 
 embedding = tokens . mean ( dim = 1 ) # one vector per window, e.g. for a linear probe 
 device is "eeg" , "meg" , "ieeg" , "fnirs" or "fmri" , and the model a released size, "xtiny" , "tiny" , "small" or "base" ( revision= pins a Hub revision), or the path of a local checkpoint: a downloaded release or one of your pretraining runs. 

 Expected inputs : to pass tensors without load_processor 

 x (windows, channels, samples) and, except for fMRI, channel_positions ; for iEEG and fNIRS, regions and types, where known, go in channel_regions and channel_types . 

 Device 
 Sampling 
 Filters 
 Scaling 
 Window 
 One token 
 Channel description 

 EEG 
 200 Hz 
 band-pass 0.1–75 Hz, notch 50 and 60 Hz 
 robust scaling per channel, clipped at ±20 
 8 s 
 0.5 s of a channel 
 3D position in MNI305, metres 

 MEG (magnetometers, gradiometers) 
 200 Hz 
 as EEG 
 as EEG 
 8 s 
 0.5 s of a sensor 
 MNI305 position (3), direction (3), one-hot magnetometer / gradiometer (2) 

 iEEG (sEEG, ECoG, DBS) 
 500 Hz 
 band-pass 0.1–200 Hz, notch 50 and 60 Hz 
 as EEG 
 8 s 
 0.5 s of a contact 
 3D position in the head frame, metres × 4.348; region and type optional 

 fMRI 
 1 Hz 
 detrended 
 z-scored per grayordinate 
 16 s, from 5 s after the stimulus window 
 2 s of a Glasser parcel (or subcortical structure) 
 the 91k fs_LR CIFTI grayordinates, in standard order 

 fNIRS (each pair's HbO and HbR as consecutive channels) 
 5 Hz 
 band-pass 0.01–0.5 Hz 
 robust scaling, clipped at ±5 
 16 s, from 5 s after the stimulus window 
 2 s of a source–detector pair 
 MNI305 position of the pair's midpoint, metres; region and type optional; pairs closer than 15 mm dropped 

 Stimulus 
 20 Hz 
 – 
 – 
 the brain window's 
 50 ms 
 5,120 features: Llama-3.2-3B (3,072), w2v-BERT 2.0 (1,024), DINOv2-large (1,024) 

 Evaluate on NeuralBench 
 pip install neuralbench
neuralbench eeg lite -m universal_brain_eeg -w frozen_no-agg_attentive lpft_no-agg_attentive 
 --checkpoint hf://facebook/universal-brain-small selects another size. 
 Pretraining 
 The configs in universal_brain/configs/ list the datasets of the released checkpoints, and universal_brain/launch.py runs them on Slurm: 
 python -m universal_brain.launch --devices eeg meg --size base --print # show the config 
python -m universal_brain.launch --grid scaling # the released sizes 
 A dataset whose study class is not installed is skipped (the public ones come with NeuralFetch ), and NeuralBench's test data are held out of pretraining. 

 Settings : folders, Slurm and W&B 

 Folders and Slurm placement come from environment variables
( universal_brain/config_utils.py ): 

 Variable 
 Default 
 Use 

 NEURALSET_STUDY_FOLDER 
 ~/studies 
 the datasets, one folder per study 

 UNIVERSAL_BRAIN_DIR 
 ~/universal-brain 
 caches ( CACHE_DIR : cache/ ) and runs ( SAVE_DIR : results/ ) 

 NEURALSET_PRESETS_CACHE_FOLDER 
 NeuralSet's 
 the features of the preset extractors 

 SLURM_PARTITION , SLURM_QOS , SLURM_ACCOUNT , SLURM_CONSTRAINT 
 Slurm's 
 training jobs 

 EXTRACTOR_PARTITION , EXTRACTOR_QOS 
 the training jobs' 
 GPU feature extraction (stimulus features) 

 CPU_PARTITION , CPU_QOS 
 Slurm's 
 CPU jobs (brain signals, study timelines, NeuralBench launchers) 

 WANDB_HOST , WANDB_ENTITY 
 W&B's 
 logging 

 Citation 
 If you use Universal Brain Model, its code or its weights, please cite: 
 @misc { banville2026universal ,
 title = { {Universal Brain Model}: A unified architecture to scale with human brain activity } ,
 author = { Banville, Hubert and d'Ascoli, St{\'e}phane and Dahan, Simon and 
 Gadonneix, Julien and Aristimunha, Bruno and Benchetrit, Yohann and 
 Guetschel, Pierre and Rapin, J{\'e}r{\'e}my and Careil, Marl{\`e}ne and 
 L{\'e}vy, Jarod and Panchavati, Saarang and Ratouch

## HN discussion highlights (item 50832741, 253pts)

[fionaswarovskij] the repo's eeg/meg notebook identifies left/right tones and checkerboards from one second of recording. it compares a classifier on the signal with one on the frozen model's tokens, using data from one participant. the authors say it runs on a cpu in about two minutes after downloading the dataset. https://github.com/facebookresearch/universal-brain/blob/mai...

[tintor] you can use it to play jenga, paint, use computer, take beer from fridge, and many other things. https://neuralink.com/updates/robotic-arm-embodiment/ Maybe, in the near future, play music directly using your thoughts.

[yieldcrv] measure how engaged a human brain would be with ads kills focus groups or really the need to bother with analytics, they just get this model hooked in rapid iterations and send the finalized content online

[thatsabadlook] Optimize video and audio gen noise to induce diseases in viewers of short film viewers over time to sell products. Optimize ads to encourage purchase. Optimize content to instill anger against political enemy's of companies. New ways to control, harm and kill people assuredly. This is not neutral technology. It never will be either.

[sailfast] Based on the web page and what I read (just an armchair quarterback here): if they can figure out a brain signal that maps to one of the five sensors using commercial hardware then... figure out what you're watching, listening to, or trying to type or say. Actual lie detector. Actual thought detector. If someone can figure out how to do this with a dish from a distance things get scary fast. Also potentially game-changing as a brain-computer interface layer. So... who knows!

[hparadiz] Combined with the Neurolink device for an artificial eye in theory it could show you a fully digital world and you could then move within that virtual world by thinking. We might actually get full dive VR.

[computably] > If someone can figure out how to do this with a dish from a distance things get scary fast. That's almost certainly impossible. Brain waves are incredibly weak which is why you need specialized equipment just to measure at/near the scalp. With inverse-square dropoff you're not getting anything useful from a meter away.

[cfn] I did some experimental work with brain data captured with a cheap commercial device and machine learning many years ago. We tried to do classification of simple thoughts (think left/right for example) and it worked reasonably well. But the subject had to seat still in a quiet place otherwise there was too much noise in the data.

[thatsabadlook] This will almost assuredly only be used to destroy basic human rights like freedom of thought, and to manipulate people to do things they wouldn't ordinarly do. Considering how many children and adults meta has hurt over the years, game changing isn't how I would describe these efforts.

[numpad0] The methods mentioned in the repo, namely "EEG, MEG, iEEG, fMRI and fNIRS" all exist & already can kinda read brains, using various one-off rudimentary it-worked-when-we-tried-back-in-2008 means. This is a unified model that consistently interpret all those methods the same way so the data can be compared and/or combined, supposedly. In theory, you can put people in the expensive non-mobile variants or combinations of those machines to establish the high resolution baseline(fMRI is literally MRI machine running in the non-medical realtime monit

[rramadass] > This is a unified model that consistently interpret all those methods the same way so the data can be compared and/or combined, supposedly. And beats the existing specialized models - https://news.ycombinator.com/item?id=50834711

[petesergeant] Fuzz your brain on the fly, generating content and measuring your response to it in real time.

[augment_me] Ensure the right thoughts are being thought for social harmony for the people that need it. Imagine, no crime, no homelessness, just steer those people right.

[goatlover] Did Big Brother eradicate homelessness in Airstrip One? There was still a black market among the proles but thought crime was being ruthlessly hunted down and corrected. At least among the party members.
