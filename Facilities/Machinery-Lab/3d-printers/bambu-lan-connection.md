## Introduction ##

The Bambu Lab 3D printers in the Machinery Lab run in **LAN Only mode**. They are not bound to a Bambu cloud account; instead they join the lab network over Wi-Fi and are used directly from Bambu Studio on any PC in the same network, with the printer's access code.

This note explains how the network side works, how to add a new printer, how to connect from your PC, and what to check when the connection fails.

| Name | Model | Notes |
|:-----|:------|:------|
| bumba | Bambu Lab A1 | added 08/2024 |
| zumba | Bambu Lab H3C | added 12/2026 |

MAC addresses, serial numbers and access codes are intentionally **not** written here, since this repository is public. Read them from the printer's screen, or ask the lab responsible.

### How it works ###

- The lab has a Wi-Fi router (SSID: `powerlabiot`) that works as an access point into the wired lab network. Devices that join it are placed directly on the lab network and get their address from the university, not from the router.
- The university network only gives a proper lab address to devices whose **MAC address is registered**.
	- A registered device gets an address in the same range as the lab PCs (`144.122.x.x`).
	- An unregistered device still connects to the Wi-Fi, but gets a restricted private address (`10.144.x.x`) that the lab PCs cannot reach.
- Bambu Studio finds printers by listening for broadcast messages that each printer sends on its own subnet. So when the printer and the PC are in the same range, the printer appears in Bambu Studio by itself.

### Adding a new printer ###

1) Connect the printer to the lab Wi-Fi (`powerlabiot`) from its screen and switch it to LAN Only mode.
2) Note the printer's **MAC address** from the network page on its screen.
3) Register that MAC address to the university network. Printers have no user of their own, so the device is registered under the personal METU account of a staff member (a TA or a professor).
	- The account owner logs in to [netregister.metu.edu.tr](https://netregister.metu.edu.tr) with their METU user code and password, and adds the printer's MAC address as a new device under **wired network / EEE**.	- Check that the new record is listed as approved.
	- The number of devices per account is limited, so the registration is tied to that person. When they leave the lab, the printer must be registered again under another account.
4) Reset the printer's Wi-Fi connection (turn Wi-Fi off and on, or power-cycle the printer) so that it requests a new address. Registration may take a few minutes to become active.
5) Check the IP address on the printer's network page. It should now be in the same range as the lab PCs (`144.122.x.x`). If it still starts with `10.144.`, the registration is not active yet, or a wrong MAC address was registered.
6) Add the printer to the table above.

### Connecting from your PC ###

1) Connect your PC to the lab network (wired, or the lab Wi-Fi `powerlabiot`).
2) Open Bambu Studio and go to the **Device** tab.
3) Open the printer list at the top. Printers on the network are listed automatically; select the one you want.
4) Enter the **access code**. It is shown on the network page of the printer's screen.
5) If the printer is not in the list, add it by hand: in the same printer list choose **Bind with Access Code**, then enter the printer's IP address and access code. Depending on the Bambu Studio version, the dialog may also ask for the printer model and serial number.

Bambu Studio remembers the printer after the first successful connection, so this is done once per PC.

The access code is the only protection in LAN Only mode. Anyone on the network who has it can start, stop and delete prints and watch the camera. Share it only with people who are allowed to print; a new code can be generated from the printer's network page.

### Troubleshooting ###

- **The printer is not in the list.**
	- Compare the printer's IP address (on its screen) with your PC's (`ipconfig`). If the printer has a `10.144.x.x` address, its MAC address is not registered; see *Adding a new printer*.
	- If the addresses are in the same range, check that the printer can be reached: `ping <printer-ip>`.
	- If `ping` works, add the printer by hand with **Bind with Access Code** (step 5 of *Connecting from your PC*).
- **`Connect <name> failed! [SN:..., code=-1]`**
	- Bambu Studio knows the printer but cannot open a connection to it. This is a network problem, not a wrong access code. Check the address range and `ping` as above.
- **The printer was working and disappeared.**
	- Its IP address may have changed. Read the new one from the printer's screen and reconnect in Bambu Studio.

### Printers on a different subnet ###

If your PC can reach the printer (`ping` works) but is on a different subnet or VLAN, or connected over a VPN, the printer's broadcast messages do not arrive and Bambu Studio does not list it. There are two ways around this:

- Use **Bind with Access Code** in the Bambu Studio printer list and enter the IP address and access code, as in step 5 above.
- If that does not work (the dialog is reported to fail on some Bambu Studio and firmware versions), run [bambulab-discover.ps1](./bambulab-discover.ps1) while Bambu Studio is open. It sends the announcement to Bambu Studio on behalf of the printer:

```powershell
.\bambulab-discover.ps1 -PrinterIP <printer-ip> -Serial <serial-number> -Model <model-code> -Name <name>
```

The serial number is on the printer's screen under the device information page. Model codes are listed at the top of the script (A1 is `N2S`, H3C is `N10`).

The script only makes the printer appear in the list. It cannot help when the PC has no route to the printer at all, which is the case for an unregistered printer on a `10.144.x.x` address.

Discovery script based on the work of [gashton](https://github.com/gashton) and [fritzw](https://github.com/fritzw).

*Ozgur Gulsuna 2026*
