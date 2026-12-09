# Announce a Bambu Lab printer to Bambu Studio / OrcaSlicer on this PC by sending
# a fake SSDP response to the port the slicer listens on (2021/udp).
# Use when the printer is on another subnet/VLAN and is not discovered automatically.
#
# Based on the script by gashton <https://github.com/gashton> and Fritz Webering <https://github.com/fritzw>
#
# Example:
#   .\bambulab-discover.ps1 -PrinterIP <printer-ip> -Serial <serial-number>
#   .\bambulab-discover.ps1 -PrinterIP <printer-ip> -Serial <serial-number> -Loop
param (
    [Parameter(Mandatory = $true)] [string]$PrinterIP,   # printer screen: Settings > WLAN
    [Parameter(Mandatory = $true)] [string]$Serial,      # printer screen: Settings > Device
    # Model code: H3C = N10, A1 = N2S, A1 mini = N1, P1P = C11, P1S = C12, X1E = C13,
    #             H2D = O1D, H2S = O1S, H2C = O1C2, P2S = N7, X2D = N6,
    #             X1C = 3DPrinter-X1-Carbon, X1 = 3DPrinter-X1
    [string]$Model = "N10",
    [string]$Name = "zumba",         # any name; shown in the slicer
    [string]$TargetIP = "127.0.0.1",  # PC running the slicer
    [switch]$Loop                     # resend every 5 s until Ctrl+C
)

$port = 2021
$udpClient = New-Object System.Net.Sockets.UdpClient

try {
    do {
        $message = "HTTP/1.1 200 OK`r`n" +
            "Server: Buildroot/2018.02-rc3 UPnP/1.0 ssdpd/1.8`r`n" +
            "Date: $((Get-Date).ToUniversalTime().ToString('R'))`r`n" +
            "Location: $PrinterIP`r`n" +
            "ST: urn:bambulab-com:device:3dprinter:1`r`n" +
            "EXT:`r`n" +
            "USN: $Serial`r`n" +
            "Cache-Control: max-age=1800`r`n" +
            "DevModel.bambu.com: $Model`r`n" +
            "DevName.bambu.com: $Name`r`n" +
            "DevSignal.bambu.com: -44`r`n" +
            "DevConnect.bambu.com: lan`r`n" +
            "DevBind.bambu.com: free`r`n`r`n"

        $bytes = [System.Text.Encoding]::ASCII.GetBytes($message)
        $sent = $udpClient.Send($bytes, $bytes.Length, $TargetIP, $port)
        if ($sent -ne $bytes.Length) {
            Write-Host "Mismatch: sent $sent of $($bytes.Length) bytes"
        } else {
            Write-Host "Announced $Name ($Model, $Serial) at $PrinterIP to ${TargetIP}:$port"
        }
        if ($Loop) { Start-Sleep -Seconds 5 }
    } while ($Loop)
}
finally {
    $udpClient.Close()
}
