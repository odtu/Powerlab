## Introduction ##

Some PowerLab computers can be used **remotely**: you sit at your own laptop, at home or anywhere on campus, and see and control the desktop of a lab computer over the network. The programs run on the lab computer, so your laptop only shows the screen. This lets you run long and heavy jobs on the lab computers without keeping your own computer busy, and leave them running overnight.

The connection uses **Windows Remote Desktop**, which is built into Windows. The computers, their hardware and which of them accept remote connections are listed in [computer-inventory.md](./computer-inventory.md).

IP addresses, user names and passwords are intentionally **not** written here, since this repository is public. To get them, contact Metin Özdemir (see *Contact* below).

### What can I use it for? ###

- **Finite element analysis (FEA):** electromagnetic, thermal or structural models (for example ANSYS Maxwell/Mechanical, COMSOL, FEMM) whose solutions take hours or need a lot of memory.
- **Optimization:** genetic algorithms, parameter sweeps and design-space studies in MATLAB or Python, which run for hours or days and need many cores.
- **Circuit and system simulation:** PLECS, Simulink, LTspice and similar, especially long runs and batch simulations.
- **GPU computing:** DESKTOP-22577QG has an NVIDIA RTX A2000, the only CUDA graphics card in the list (needed, for example, for MATLAB `gpuArray` or for training neural networks).
- **Data processing:** large measurement files and post-processing that would be slow on a laptop.


### How it works ###

- Your computer connects to the lab computer's IP address. For this, your computer must be able to reach that address over the network (see *Which network do I need?*).
- The lab computers are connected to the university network by cable. Like every device in the lab, a computer only gets a proper lab address (`144.122.x.x`) when its **MAC address is registered** to the university network. This registration is done by the lab staff, with the same procedure as for the 3D printers (see *Adding a new printer* in [bambu-lan-connection.md](../../Machinery-Lab/3d-printers/bambu-lan-connection.md)).
- **Only one person can use a computer at a time.** Windows desktop editions allow a single session. If you connect while someone else is signed in, locally or remotely, Windows asks them to let you in and disconnects them if they do not answer. Check that nobody is using the computer before you connect.

### Which network do I need? ###

- **In the lab:** the wired lab network or the lab Wi-Fi (`powerlabiot`) both work.
- **Elsewhere on campus** (eduroam or another department's network): this may work directly. If the connection fails, connect to the METU VPN first.
- **Outside the campus:** connect to the **METU VPN** first, then start Remote Desktop. The VPN is set up with your METU user code and password; installation guides for Windows, macOS, Linux, Android and iOS are on the [METU Computer Center VPN pages](https://faq.cc.metu.edu.tr/groups/vpn-service).
	- The VPN speed is limited per user. This is enough for Remote Desktop, but copying large files over the VPN is slow.
- If you cannot connect even over the VPN, contact Metin.

### Getting access ###

The computers are shared, so access is given person by person.

1) Look at the [inventory](./computer-inventory.md) and work out what you need: the kind of job (FEA, optimization, simulation…), roughly how long it will run, and which software it needs.
2) Contact Metin with this information. You will get:
	- the computer that suits your job and is free at that time,
	- its IP address,
	- a user name and password.
3) If you will connect from outside the campus, set up the METU VPN on your computer beforehand (see *Which network do I need?*).
4) Connect as described in the next section. When your work is finished, copy your results, delete your files from the lab computer and let Metin know, so that the computer can be given to someone else.

### Connecting from your computer ###

You need the three things you got in *Getting access*: the computer's **IP address**, your **user name** and your **password**.

**Windows**

1) Connect to the right network (see above).
2) Press `Windows + R`, type `mstsc` and press Enter. *Remote Desktop Connection* opens.
3) In **Computer**, enter the IP address of the lab computer.
4) Click **Show Options** and enter the user name.
	- For a local account, write it with the computer name in front: `DESKTOP-XXXXXXX\username`.
	- For a Microsoft account, use its e-mail address.
5) Click **Connect** and enter the password. The first time, Windows warns that the certificate cannot be verified; check that the name shown is the computer you expect, tick *Don't ask me again* and continue.
6) Optional, under **Show Options**:
	- **Display:** choose the screen size, or full screen.
	- **Local Resources:** keep *Clipboard* on to copy and paste text and files; under *More…* you can share a drive of your laptop to move files.
	- **General → Save As:** saves the connection as an `.rdp` file, so next time you only double-click it.

**macOS, iPhone, iPad and Android:** install **Windows App** (formerly *Microsoft Remote Desktop*) from the App Store or Google Play, choose **Add PC**, and enter the same IP address, user name and password.

**Linux:** use Remmina (with the RDP plugin) or `xfreerdp` with the same information.

### Good practice ###

- **Leave a running job by disconnecting, not by signing out.** Closing the Remote Desktop window only disconnects you: your programs keep running and you can connect again later to check them. Signing out (*Start → your user → Sign out*) closes all your programs; do it when you are finished and nothing of yours is running.
- **Never shut down or restart the computer remotely.** Nobody can switch it on again from outside the lab.
- **Do not change power, sleep or network settings.** They are set so that the computer stays on and reachable.
- **Keep your files in your own folder** and delete what you no longer need when your work is finished. The computers are not backed up: copy your results to your own computer or the lab NAS.
- **Do not install software** without asking first.
- **Agree on long jobs:** if a job will keep a computer busy for a long time, tell Metin Özdemir and the people who use that computer, so that nobody disconnects you in the middle of it.
- Do not share the passwords with anyone else. Anyone with a password can use the computer and see the files on it.

### Troubleshooting ###

- **"Remote Desktop can't connect to the remote computer".**
	- Check that you are on the right network, or connected to the VPN.
	- Check that the computer can be reached: `ping <ip-address>`, then `Test-NetConnection <ip-address> -Port 3389` in PowerShell.
	- The computer may be switched off, or its IP address may have changed. Ask Metin Özdemir for the current address.
- **The password is not accepted.**
	- Use the account password, not a PIN.
	- For a local account, write the user name as `DESKTOP-XXXXXXX\username`; for a Microsoft account, use its e-mail address and the Microsoft account password.
- **"Another user is signed in".** Someone else is using the computer. Do not force the connection; agree with them on a time, or use another computer.
- **Black or frozen screen after connecting.** Wait a few seconds; if it does not recover, disconnect and connect again.

### Contact ###

For access (IP addresses, user names and passwords), for questions about which computer to use, and when something does not work, contact **Metin**.

