from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.option_util import coerce_legacy_value


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        module = context.module
        params = context.params
        list_computers = params["IPs"]

        script_end = (
            "\n"
            + """$Servers = Get-DomainComputer | ForEach-Object {try{Resolve-DNSName $_.dnshostname -Type A -errorAction SilentlyContinue}catch{Write-Warning 'Computer Offline or Not Responding'} } | Select-Object -ExpandProperty IPAddress -ErrorAction SilentlyContinue; $count = 0; $subarry =@(); foreach($i in $Servers){$IPByte = $i.Split("."); $subarry += $IPByte[0..2] -join"."} $final = $subarry | group; Write-Output{The following subnetworks were discovered:}; $final | ForEach-Object {Write-Output "$($_.Name).0/24 - $($_.Count) Hosts"}; """
        )

        if list_computers:
            script_end += "$Servers;"

        for option, raw_value in params.items():
            values = coerce_legacy_value(raw_value)
            if (
                option.lower() != "agent"
                and option.lower() != "outputfunction"
                # IPs is a native bool consumed above via `list_computers`; it is
                # never a CLI switch on this standalone pipeline, so skip it here
                # (otherwise an unset IPs leaked as a stray "-IPs False").
                and option.lower() != "ips"
                and values
                and values != ""
            ):
                if values.lower() == "true":
                    # if we're just adding a switch
                    script_end += " -" + str(option)
                else:
                    script_end += " -" + str(option) + " " + str(values)

        outputf = params.get("OutputFunction", "Out-String")
        script_end += (
            f" | {outputf} | "
            + '%{$_ + "`n"};"`n'
            + str(module.name.split("/")[-1])
            + ' completed!"'
        )

        return context.finish(script_end, trim_powerview=False)
